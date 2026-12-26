#!/usr/bin/env python3
import argparse
import concurrent.futures
import datetime
import difflib
import hashlib
import html
import html.parser
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
LIBRARY = SKILL / "library"
GUIDES = LIBRARY / "guides"
INDEX = LIBRARY / "index.md"
STATE = LIBRARY / "sources.json"
CACHE = LIBRARY / ".cache"
TIMEOUT_SECONDS = 40
PARALLEL_FETCHES = 6
SHORTEST_REAL_PAGE = 400
REQUIRED = ("title", "url", "fetch_url", "publisher", "published", "read", "scope", "license", "group", "when")
GROUPS = (
    "Target model",
    "Finding the gaps",
    "General writing of prompts",
    "Coding in a repo",
    "Long, unattended or multi-agent work",
    "Research, analysis and writing",
    "Documents, images and data",
    "Interfaces and visual work",
    'Defining and checking "done"',
    "Prompts that other people or systems reuse",
)


class PageText(html.parser.HTMLParser):
    SKIPPED = {"script", "style", "noscript", "svg", "nav", "footer", "header", "form", "button", "template"}
    BLOCKS = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "br", "pre", "blockquote", "section", "article"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIPPED:
            self.depth += 1
        elif tag in self.BLOCKS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIPPED and self.depth:
            self.depth -= 1
        elif tag in self.BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)


def read_guide(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError(f"{path.name}: no header between --- lines")
    header = {}
    for line in match.group(1).splitlines():
        name, separator, value = line.partition(": ")
        if not separator:
            raise ValueError(f"{path.name}: cannot read the header line {line!r}")
        try:
            header[name] = json.loads(value) if value.startswith('"') else value
        except ValueError:
            raise ValueError(f"{path.name}: the value of {name} is not a valid quoted string") from None
    return header, match.group(2)


def all_guides():
    try:
        return {path.stem: read_guide(path) for path in sorted(GUIDES.glob("*.md"))}
    except ValueError as failure:
        sys.exit(f"{failure}. Fix the header, then run this again.")


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save_state(state):
    state = {name: entry for name, entry in state.items() if (GUIDES / f"{name}.md").exists()}
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def build_index(guides):
    lines = [
        "# Library index",
        "",
        f"{len(guides)} guides, one line each. Pick by what the draft asks for and open `library/guides/<name>.md`. "
        "Usually two to five fit. A line with models in brackets holds advice or results for those models only.",
    ]
    for group in GROUPS:
        members = [(name, header) for name, (header, _) in guides.items() if header["group"] == group]
        if not members:
            continue
        lines += ["", f"## {group}", ""]
        for name, header in members:
            models = f"[{header['models']}] " if header["scope"] == "model-specific" else ""
            lines.append(f"- {name}: {models}{header['when']}")
    return "\n".join(lines) + "\n"


def page_to_text(raw, content_type):
    text = raw.decode("utf-8", errors="replace")
    if "html" in content_type or text.lstrip()[:15].lower().startswith(("<!doctype html", "<html")):
        body = re.search(r"<article\b.*</article>", text, re.S | re.I) or re.search(r"<main\b.*</main>", text, re.S | re.I)
        parser = PageText()
        parser.feed(body.group(0) if body else text)
        text = html.unescape("".join(parser.parts))
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in text.splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


def fetch_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; guide-library-refresh)"})
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        text = page_to_text(response.read(), response.headers.get("Content-Type", ""))
    if len(text) < SHORTEST_REAL_PAGE:
        raise ValueError(f"only {len(text)} characters of text came back")
    return text


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fetch_one(name, url, state):
    known = state.get(name, {})
    current, latest, change = CACHE / f"{name}.txt", CACHE / f"{name}.new.txt", CACHE / f"{name}.diff"
    latest.unlink(missing_ok=True)
    change.unlink(missing_ok=True)
    try:
        text = fetch_text(url)
    except (urllib.error.URLError, ValueError, OSError) as failure:
        reason = getattr(failure, "reason", None) or failure
        return name, "failed", f"{url}  {reason}"
    latest.write_text(text, encoding="utf-8")
    if known.get("sha256") == digest(text):
        return name, "same", str(latest)
    if not known.get("sha256"):
        return name, "first", str(latest)
    if current.exists():
        before = current.read_text(encoding="utf-8").splitlines(keepends=True)
        change.write_text("".join(difflib.unified_diff(before, text.splitlines(keepends=True), "before", "after", n=1)), encoding="utf-8")
        return name, "changed", f"{latest}  diff: {change}"
    return name, "changed", f"{latest}  (no earlier copy here, so compare it with the guide)"


def choose(names, guides):
    unknown = sorted(set(names) - set(guides))
    if unknown:
        sys.exit(f"No guide with this name: {', '.join(unknown)}")
    return {name: guides[name] for name in names} if names else guides


def command_fetch(args):
    guides = choose(args.names, all_guides())
    state = load_state()
    CACHE.mkdir(exist_ok=True)
    counts = {}
    with concurrent.futures.ThreadPoolExecutor(PARALLEL_FETCHES) as pool:
        jobs = [pool.submit(fetch_one, name, header["fetch_url"], state) for name, (header, _) in guides.items()]
        for job in jobs:
            name, status, detail = job.result()
            counts[status] = counts.get(status, 0) + 1
            print(f"{status:8} {name}  {detail}")
    print("\n" + ", ".join(f"{count} {status}" for status, count in sorted(counts.items())))
    return 0


def command_record(args):
    guides = choose(args.names, all_guides())
    state = load_state()
    today = datetime.date.today().isoformat()
    missing = [name for name in guides if not (CACHE / f"{name}.new.txt").exists()]
    if missing:
        sys.exit(f"Not fetched yet, so nothing to record: {', '.join(missing)}. Run fetch first.")
    for name in guides:
        latest = CACHE / f"{name}.new.txt"
        state[name] = {"sha256": digest(latest.read_text(encoding="utf-8")), "read": today}
        latest.replace(CACHE / f"{name}.txt")
        (CACHE / f"{name}.diff").unlink(missing_ok=True)
        path = GUIDES / f"{name}.md"
        path.write_text(re.sub(r"^read: .*$", f"read: {today}", path.read_text(encoding="utf-8"), count=1, flags=re.M), encoding="utf-8")
    save_state(state)
    print(f"Recorded {len(guides)} sources as read on {today}.")
    return 0


def command_index(_):
    guides = all_guides()
    INDEX.write_text(build_index(guides), encoding="utf-8")
    print(f"Wrote {INDEX.relative_to(SKILL)} with {len(guides)} guides.")
    return 0


def command_check(_):
    problems = []
    guides = {}
    for path in sorted(GUIDES.glob("*.md")):
        try:
            guides[path.stem] = read_guide(path)
        except ValueError as failure:
            problems.append(str(failure))
    urls = {}
    for name, (header, body) in guides.items():
        problems += [f"{name}: header has no {field}" for field in REQUIRED if not header.get(field)]
        if header.get("scope") not in ("general", "model-specific"):
            problems.append(f"{name}: scope must be general or model-specific")
        if header.get("scope") == "model-specific" and not header.get("models"):
            problems.append(f"{name}: a model-specific guide must name its models")
        if header.get("group") not in GROUPS:
            problems.append(f"{name}: unknown group {header.get('group')!r}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", header.get("read", "")):
            problems.append(f"{name}: read must be a date such as 2026-01-31")
        if "**Use when:**" not in body or not re.search(r"^## Rules\n+- ", body, re.M):
            problems.append(f"{name}: needs a 'Use when' line and a Rules list")
        if header.get("url") in urls:
            problems.append(f"{name}: same url as {urls[header['url']]}")
        urls[header.get("url")] = name
    if not problems and (not INDEX.exists() or INDEX.read_text(encoding="utf-8") != build_index(guides)):
        problems.append("library/index.md is out of date. Run: library.py index")
    names = set(guides)
    core = (SKILL / "core.md").read_text(encoding="utf-8")
    for bracket in re.findall(r"\[([^\]]+)\](?!\()", core):
        problems += [f"core.md names a guide that is not in the library: {item}" for item in re.split(r",\s*", bracket) if item != "User" and item not in names]
    for page in [SKILL / "SKILL.md", *SKILL.glob("*.md"), INDEX, LIBRARY / "unread.md"]:
        if not page.exists():
            problems.append(f"missing file: {page.relative_to(SKILL)}")
            continue
        for target in re.findall(r"\]\((?!https?:|#)([^)]+)\)", page.read_text(encoding="utf-8")):
            if not (page.parent / target.split("#")[0]).exists():
                problems.append(f"{page.relative_to(SKILL)}: broken link to {target}")
    print("\n".join(problems) if problems else f"OK: {len(guides)} guides, index up to date, links and names valid.")
    return 1 if problems else 0


def main():
    parser = argparse.ArgumentParser(description="Keep the guide library of the promptly skill in order.")
    commands = parser.add_subparsers(required=True)
    for name, call, text in (
        ("fetch", command_fetch, "read sources again and report what changed; changes no guide"),
        ("record", command_record, "mark fetched sources as read today"),
        ("index", command_index, "rebuild library/index.md from the guide headers"),
        ("check", command_check, "check headers, links, names and the index"),
    ):
        command = commands.add_parser(name, help=text)
        if name in ("fetch", "record"):
            command.add_argument("names", nargs="*" if name == "fetch" else "+", help="guide names without .md")
        command.set_defaults(call=call)
    args = parser.parse_args()
    sys.exit(args.call(args))


if __name__ == "__main__":
    main()
