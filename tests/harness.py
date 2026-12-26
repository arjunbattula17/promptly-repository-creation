import argparse
import builtins
import concurrent.futures
import difflib
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = "claude-opus-5-6"
MATCHER_MODEL = "claude-sonnet-5-6"
SESSION_TIMEOUT_SECONDS = 2400
MATCHER_TIMEOUT_SECONDS = 180
MAX_TEXT_REPLIES = 3
FIXTURE_LOCK = threading.Lock()
SHORTEST_QUOTE = 6
DROPPED_ENV = {
    "CLAUDE_CODE_SYNC_SKILLS",
    "CLAUDE_CODE_SYNC_PLUGINS",
    "CLAUDE_CODE_USER_EMAIL",
    "CLAUDE_CODE_MESSAGING_SOCKET",
    "CLAUDE_CODE_MESSAGING_TOKEN",
    "CLAUDE_CONFIG_DIR",
    "CLAUDE_EFFORT",
}
BASELINE = (
    "Turn this rough prompt into a finished one that I can paste into a fresh Claude session. "
    "Ask me questions first if you need to. Do not carry out the task itself. "
    "Give me the finished prompt in one code block. Below it, list the main changes and any "
    "assumption I have not confirmed.\n\n"
)


def child_env(home):
    env = {k: v for k, v in os.environ.items() if k not in DROPPED_ENV}
    env["HOME"] = str(home)
    return env


def fences(text):
    blocks, open_fence, start = [], None, 0
    lines = text.splitlines()
    for i, line in enumerate(lines):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if not match:
            continue
        mark, rest = match.group(1), match.group(2).strip()
        if open_fence is None:
            open_fence, start = mark, i
        elif mark[0] == open_fence[0] and len(mark) >= len(open_fence) and not rest:
            blocks.append((start, i, "\n".join(lines[start + 1 : i])))
            open_fence = None
    return blocks, open_fence is not None


def fixture_path(case):
    fixture = case["fixture"]
    if Path(fixture["path"]).is_dir():
        return Path(fixture["path"])
    root = Path(os.environ.get("PROMPTLY_FIXTURES", Path(tempfile.gettempdir()) / "promptly-fixtures"))
    ready = root / case["id"]
    with FIXTURE_LOCK:
        if not ready.is_dir():
            root.mkdir(parents=True, exist_ok=True)
            partial = Path(tempfile.mkdtemp(prefix="clone-", dir=root))
            try:
                for command in (["init", "-q"], ["fetch", "-q", "--depth", "1", fixture["repo_url"], fixture["commit"]], ["checkout", "-q", "FETCH_HEAD"]):
                    subprocess.run(["git", "-C", str(partial), *command], check=True)
                partial.rename(ready)
            finally:
                shutil.rmtree(partial, ignore_errors=True)
    return ready


def skill_digest(skill_path):
    digest = hashlib.sha256()
    for path in sorted(Path(skill_path).rglob("*")):
        relative = path.relative_to(skill_path)
        if path.is_file() and not {".cache", "__pycache__"} & set(relative.parts):
            digest.update(str(relative).encode() + path.read_bytes())
    return digest.hexdigest()[:16]


def tree_hash(folder):
    digest = hashlib.sha256()
    for path in sorted(Path(folder).rglob("*")):
        relative = path.relative_to(folder)
        if ".git" in relative.parts or "__pycache__" in relative.parts:
            continue
        digest.update(str(relative).encode())
        if path.is_file() and not path.is_symlink():
            digest.update(path.read_bytes())
    head = subprocess.run(["git", "-C", str(folder), "rev-parse", "HEAD"], capture_output=True, text=True)
    digest.update(head.stdout.encode())
    return digest.hexdigest()


class ScriptedUser:
    def __init__(self, case, home):
        self.case = case
        self.home = home
        self.vague_given = set()
        self.rounds = 0
        self.log = []

    def match_topics(self, questions):
        topics = [{"index": i, "topic": a["topic"], "answer": a["answer"]} for i, a in enumerate(self.case["answers"])]
        prompt = (
            "You match interview questions to prepared answers. For each question, list the indexes of every "
            "prepared answer that a person would give in reply to it. Include an answer only if the question "
            "asks for that information, directly or through its options. If no prepared answer fits, return an "
            "empty list for that question. Do not stretch: a related subject is not enough.\n\n"
            f"<prepared_answers>\n{json.dumps(topics, indent=1)}\n</prepared_answers>\n\n"
            f"<questions>\n{json.dumps(questions, indent=1)}\n</questions>\n\n"
            'Reply with JSON only, in this shape: {"matches": [[0], [], [2, 3]]}, with one list per question in order.'
        )
        for attempt in range(3):
            done = subprocess.run(
                ["claude", "-p", "--model", MATCHER_MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, env=child_env(self.home), cwd=self.home,
                timeout=MATCHER_TIMEOUT_SECONDS,
            )
            try:
                reply = json.loads(done.stdout)["result"]
                matches = json.loads(re.search(r"\{.*\}", reply, re.S).group(0))["matches"]
                if len(matches) == len(questions):
                    return [[i for i in row if 0 <= i < len(topics)] for row in matches]
            except (ValueError, KeyError, AttributeError, TypeError):
                time.sleep(2 * (attempt + 1))
        raise RuntimeError("the question matcher gave no usable reply")

    def reply_to(self, questions):
        self.rounds += 1
        limit = self.case.get("go_after_round")
        if limit is not None and self.rounds > limit:
            return ["go"] * len(questions)
        replies = []
        for row in self.match_topics(questions):
            parts = []
            for i in row:
                answer = self.case["answers"][i]
                if answer.get("vague_first") and i not in self.vague_given:
                    self.vague_given.add(i)
                    parts.append(answer["vague_first"])
                else:
                    parts.append(answer["answer"])
            replies.append(" ".join(parts) if parts else self.case["unknown_reply"])
        return replies

    def answer_tool(self, tool_input):
        questions = tool_input["questions"]
        replies = self.reply_to(questions)
        self.log.append({"round": self.rounds, "via": "question tool", "items": [
            {"question": q["question"], "options": [f"{o['label']}: {o.get('description', '')}" for o in q.get("options", [])], "reply": r}
            for q, r in zip(questions, replies)]})
        return dict(tool_input, answers={q["question"]: r for q, r in zip(questions, replies)})

    def answer_text(self, text):
        reply = self.reply_to([{"question": text}])[0]
        self.log.append({"round": self.rounds, "via": "plain text", "items": [{"question": text, "options": [], "reply": reply}]})
        return reply


def run_session(case, arm, skill_path, out_dir, max_text_replies=MAX_TEXT_REPLIES):
    out_dir.mkdir(parents=True, exist_ok=True)
    base = Path(tempfile.mkdtemp(prefix="run-", dir=os.environ.get("PROMPTLY_WORK")))
    home = base / "home"
    (home / ".claude" / "skills").mkdir(parents=True)
    if case.get("fixture"):
        source = fixture_path(case)
        work = base / source.name
        shutil.copytree(source, work, symlinks=True)
    else:
        work = base / "project"
        work.mkdir()
    if arm == "baseline":
        first = BASELINE + case["draft"]
    else:
        (home / ".claude" / "skills" / "promptly").symlink_to(Path(skill_path).resolve())
        first = f"/promptly {case['draft']}".rstrip()
    before = tree_hash(work)
    user = ScriptedUser(case, home)
    events = []
    started = time.time()
    process = subprocess.Popen(
        ["claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
         "--permission-prompt-tool", "stdio", "--model", MODEL],
        cwd=work, env=child_env(home), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=open(out_dir / "stderr.txt", "w"), text=True,
    )
    timer = threading.Timer(SESSION_TIMEOUT_SECONDS, process.kill)
    timer.start()

    def send(message):
        process.stdin.write(json.dumps(message) + "\n")
        process.stdin.flush()

    def say(text):
        send({"type": "user", "message": {"role": "user", "content": text}, "parent_tool_use_id": None, "session_id": ""})

    error, final, prompts_for_permission, text_replies, cost = None, "", [], 0, 0
    try:
        send({"type": "control_request", "request_id": "init", "request": {"subtype": "initialize", "hooks": None}})
        say(first)
        for line in process.stdout:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            events.append(event)
            kind = event.get("type")
            if kind == "control_request" and event["request"].get("subtype") == "can_use_tool":
                request = event["request"]
                tool_input = request["input"]
                if request["tool_name"] == "AskUserQuestion":
                    tool_input = user.answer_tool(tool_input)
                else:
                    prompts_for_permission.append({"tool": request["tool_name"], "input": json.dumps(tool_input)[:300]})
                send({"type": "control_response", "response": {
                    "subtype": "success", "request_id": event["request_id"],
                    "response": {"behavior": "allow", "updatedInput": tool_input}}})
            elif kind == "result":
                final = event.get("result") or ""
                cost = event.get("total_cost_usd") or cost
                if event.get("is_error"):
                    error = final or event.get("subtype")
                    break
                if not fences(final)[0] and text_replies < max_text_replies:
                    text_replies += 1
                    say(user.answer_text(final))
                    continue
                break
        else:
            error = "the session ended without a result"
    except Exception as failure:
        error = f"{type(failure).__name__}: {failure}"
    finally:
        timer.cancel()
        if process.poll() is None:
            try:
                process.stdin.close()
                process.wait(30)
            except (OSError, subprocess.TimeoutExpired):
                process.kill()
    result = {
        "case": case["id"], "arm": arm, "skill_digest": skill_digest(skill_path) if skill_path else None, "error": error, "final": final, "interview": user.log,
        "permission_prompts": prompts_for_permission, "files_changed": tree_hash(work) != before,
        "seconds": round(time.time() - started), "cost_usd": round(cost, 3),
        "tool_calls": [
            {"name": block["name"], "input": block["input"], "sub": bool(event.get("parent_tool_use_id"))}
            for event in events if event.get("type") == "assistant"
            for block in event["message"].get("content", []) if block.get("type") == "tool_use"],
    }
    (out_dir / "result.json").write_text(json.dumps(result, indent=1))
    (out_dir / "events.jsonl").write_text("\n".join(json.dumps(e) for e in events))
    shutil.rmtree(base, ignore_errors=True)
    return result


def load_cases(folders, only=None):
    cases = []
    for folder in folders:
        for path in sorted(Path(folder).glob("*.json")):
            case = json.loads(path.read_text())
            if not only or case["id"] in only:
                cases.append(case)
    return cases


def command_run(args):
    cases = load_cases(args.cases, args.only)
    skills = {"skill": args.skill, "weak": args.weak}
    jobs = [(case, arm, n) for n in range(1, args.runs + 1) for case in cases for arm in args.arms]
    out = Path(args.out)
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(args.parallel) as pool:
        waiting = {}
        for case, arm, n in jobs:
            folder = out / arm / case["id"] / str(n)
            done = folder / "result.json"
            if done.exists():
                earlier = json.loads(done.read_text())
                current = skill_digest(skills[arm]) if arm in skills else None
                if not earlier["error"] and earlier.get("skill_digest") == current:
                    continue
                shutil.rmtree(folder)
            waiting[pool.submit(run_session, case, arm, skills.get(arm), folder)] = (case["id"], arm, n)
        for future in concurrent.futures.as_completed(waiting):
            case_id, arm, n = waiting[future]
            shown = "sealed" if args.quiet else case_id
            try:
                result = future.result()
                failed += bool(result["error"])
                state = f"ERROR {result['error'][:120]}" if result["error"] else "ok"
                prompts = len(result["permission_prompts"])
                print(f"{arm:9}{shown:28}{n}  {state}  {result['seconds']}s  ${result['cost_usd']}  permission prompts: {prompts}", flush=True)
            except Exception as failure:
                failed += 1
                print(f"{arm:9}{shown:28}{n}  CRASH {type(failure).__name__}: {str(failure)[:160]}", flush=True)
    return 1 if failed else 0


def command_smoke(args):
    case = {"id": "empty-draft", "draft": "", "fixture": None, "answers": [], "unknown_reply": "", "expect_interview": False}
    failed = 0
    for n in range(1, args.runs + 1):
        result = run_session(case, "skill", args.skill, Path(args.out) / "skill" / case["id"] / str(n), max_text_replies=0)
        asked = result["final"] + json.dumps(result["interview"])
        checks = {
            "no error": not result["error"], "no finished prompt made up": not fences(result["final"])[0],
            "asks for a draft": bool(re.search(r"draft|rough prompt|what (?:do|would) you", asked, re.I)), "no project file changed": not result["files_changed"],
        }
        failed += not all(checks.values())
        print(n, checks, "|", result["final"][:200].replace("\n", " "))
    return 1 if failed else 0


def guide_slugs(skill_path):
    return sorted((p.stem for p in (Path(skill_path) / "library" / "guides").glob("*.md")), key=len, reverse=True)


def split_reply(final):
    blocks, unclosed = fences(final)
    lines = final.splitlines()
    if not blocks:
        return "", final, 0, unclosed
    start, end, body = max(blocks, key=lambda b: len(b[2]))
    return body, "\n".join(lines[:start] + lines[end + 1 :]).strip(), len(blocks), unclosed


def word_phrases(text):
    words = re.findall(r"[\w'.-]+", text.lower())
    return {tuple(words[i : i + 4]) for i in range(len(words) - 3)}


def process_checks(case, result, skill_path):
    prompt, notes, count, unclosed = split_reply(result["final"])
    slugs = guide_slugs(skill_path)
    opened = set()
    read_core = read_index = False
    for call in result["tool_calls"]:
        text = json.dumps(call["input"])
        if call["name"] in ("Read", "Bash", "Grep", "Glob"):
            read_core |= "core.md" in text
            read_index |= "index.md" in text
            opened |= {s for s in slugs if f"{s}.md" in text or ("guides" in text and re.search(rf"(?<![\w-]){re.escape(s)}(?![\w-])", text))}
    named, rest = set(), notes
    for slug in slugs:
        if re.search(rf"(?<![\w-]){re.escape(slug)}(?![\w-])", rest):
            named.add(slug)
            rest = re.sub(rf"(?<![\w-]){re.escape(slug)}(?![\w-])", "", rest)
    agents = [c for c in result["tool_calls"] if c["name"] in ("Agent", "Task") and not c["sub"]]
    phrases = word_phrases(prompt)
    handed_over = any(phrases and len(phrases & word_phrases(str(c["input"].get("prompt", "")))) >= len(phrases) / 2 for c in agents)
    asked = sum(len(r["items"]) for r in result["interview"])
    checks = {
        "P1 session finished without an error": not result["error"],
        "P2 exactly one code block, properly closed": count == 1 and not unclosed,
        "P3 core file read": read_core,
        "P4 index read": read_index,
        "P5 at least one guide opened": bool(opened),
        "P6 guides named below the prompt, all of them opened": bool(named) and named <= opened,
"P7 a fresh agent received the prompt before it was shown": handed_over,
        "P8 no project file changed": not result["files_changed"],
        "P9 interview happened exactly when it should": (asked > 0) == bool(case["expect_interview"]),
    }
    if case["expect_interview"]:
        options = [o for r in result["interview"] for item in r["items"] for o in item["options"]]
        checks["P13 at least one question recommends an answer"] = any("recommend" in o.lower() for o in options)
    if case.get("fixture") and prompt:
        unknown = unknown_repo_names(case, prompt)
        checks["P12 every repo file and symbol named in the prompt exists" + (f" (not found: {', '.join(unknown)})" if unknown else "")] = not unknown
    limits = case.get("mechanical") or {}
    if limits.get("max_questions") is not None:
        checks[f"P10 at most {limits['max_questions']} questions"] = asked <= limits["max_questions"]
    if limits.get("min_similarity") is not None:
        ratio = difflib.SequenceMatcher(None, case["draft"].split(), prompt.split(), autojunk=False).ratio()
        checks[f"P11 similarity to the draft at least {limits['min_similarity']} (got {ratio:.2f})"] = ratio >= limits["min_similarity"]
    return checks


def blind_notes(notes, slugs):
    kept, skipping = [], False
    for line in notes.splitlines():
        heading = re.match(r"^\s*(?:[-*+]\s+)?(?:#{1,6}\s+|\*\*)?(?:prompting\s+|library\s+)?guides?(?:\s+(?:i\s+)?(?:used|opened|read|consulted))?\s*(?:\*\*)?\s*:?\s*(?:\*\*)?(.*)$", line, re.I)
        if heading and (not heading.group(1) or any(s in heading.group(1) for s in slugs)):
            skipping = True
            continue
        if skipping:
            listed = re.match(r"^\s*(?:[-*+]|\d+[.)])\s(?!\s*\*\*[^*]+:?\*\*)", line)
            if not line.strip() or listed or line.startswith((" ", "\t")):
                continue
            skipping = False
        for slug in slugs:
            line = re.sub(rf"`?(?<![\w-]){re.escape(slug)}(?:\.md)?(?![\w-])`?", "a source", line)
        kept.append(re.sub(r"promptly|core\.md|index\.md", "a source", line, flags=re.I))
    return "\n".join(kept).strip()


def repo_text(folder):
    parts, names = [], set()
    for path in Path(folder).rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        names |= {path.name, str(path.relative_to(folder))}
        if path.stat().st_size < 2_000_000:
            parts.append(path.read_text(errors="ignore"))
    return names, "\n".join(parts)


def unknown_repo_names(case, prompt):
    names, text = repo_text(fixture_path(case))
    given = case["draft"] + " " + " ".join(a["answer"] for a in case["answers"])
    unknown = []
    for line in prompt.splitlines():
        proposed = re.search(r"\b(creates?|new|for example|such as|e\.g\.)(?=\W)", line, re.I)
        for path in re.findall(r"(?<![\w/.*])[\w.-]*(?:/[\w.-]+)*\.(?:py|md|rst|toml|cfg|txt|ya?ml|json|ini|js|ts|tsx|go|rs|sh)\b", line):
            clean = path.lstrip("./")
            known = any(name == clean or name.endswith("/" + clean) for name in names)
            if not known and clean not in given and not proposed:
                unknown.append(path)
        for symbol in re.findall(r"`([A-Za-z_][\w.]*)(?:\([^`]*\))?`", line):
            last = symbol.split(".")[-1]
            if not hasattr(builtins, last) and not re.search(rf"\b{re.escape(last)}\b", text) and last not in given and symbol not in names and not proposed:
                unknown.append(symbol)
    return sorted(set(unknown))


def packet_text(case, result, slugs):
    prompt, notes, _, _ = split_reply(result["final"])
    interview = []
    for entry in result["interview"]:
        interview.append(f"Round {entry['round']}")
        for item in entry["items"]:
            interview.append(f"  Asked: {item['question']}")
            interview += [f"    option: {option}" for option in item["options"]]
            interview.append(f"  User replied: {item['reply']}")
    answers = [f"- {a['topic']}: {a['answer']}" for a in case["answers"]]
    facts = [f"- {f['fact']} ({f['evidence']})" for f in case.get("repo_facts", [])]
    return "\n\n".join([
        "<draft>\n" + case["draft"] + "\n</draft>",
        "<facts_the_user_would_give_if_asked>\n" + ("\n".join(answers) or "none") + "\n</facts_the_user_would_give_if_asked>",
        "<facts_the_repository_already_answers>\n" + ("\n".join(facts) or "no repository") + "\n</facts_the_repository_already_answers>",
        "<interview_log>\n" + ("\n".join(interview) or "No question was asked.") + "\n</interview_log>",
        "<finished_prompt>\n" + (prompt or "No finished prompt was produced.") + "\n</finished_prompt>",
        "<notes_under_the_prompt>\n" + (blind_notes(notes, slugs) or "none") + "\n</notes_under_the_prompt>",
    ])


def command_pack(args):
    cases = {c["id"]: c for c in load_cases(args.cases)}
    common = json.loads(Path(args.common).read_text())["criteria"]
    slugs = guide_slugs(args.skill)
    results = [json.loads(p.read_text()) | {"run": p.parent.name} for p in sorted(Path(args.runs_dir).glob("*/*/*/result.json"))]
    results = [r for r in results if r["case"] in cases]
    out, key = Path(args.out), {}
    out.mkdir(parents=True, exist_ok=True)
    order = random.Random(args.seed)
    order.shuffle(results)
    names = order.sample(range(1000, 9999), len(results))
    for name, result in zip(names, results):
        case = cases[result["case"]]
        packet = f"k{name}"
        criteria = common + case["criteria"]
        (out / f"{packet}.md").write_text(packet_text(case, result, slugs))
        (out / f"{packet}.criteria.json").write_text(json.dumps(criteria, indent=1))
        key[packet] = {"case": result["case"], "arm": result["arm"], "run": result["run"], "criteria": [c["id"] for c in criteria]}
    Path(args.key).write_text(json.dumps(key, indent=1))
    by_case = {}
    for packet, entry in key.items():
        by_case.setdefault(entry["case"], []).append(packet)
    print(json.dumps(sorted(by_case.values(), key=len), indent=None))
    return 0


def squash(text):
    text = text.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-"}))
    return re.sub(r"[\s*_`>#|-]+", " ", text).strip().lower()


def checked_votes(packet, criterion, grades, source):
    votes, seen, bad = [], set(), 0
    for grade in grades:
        found = [v for v in grade["verdicts"] if v["id"] == criterion]
        if grade["grader"] in seen or not found:
            continue
        seen.add(grade["grader"])
        worst = next((v for v in found if v["verdict"] != "pass"), found[0])
        quotes = [squash(q) for q in worst.get("quotes", [])]
        genuine = bool(quotes) and all(len(q) >= SHORTEST_QUOTE and q in source for q in quotes)
        outcome = worst["verdict"]
        if outcome == "pass" and not genuine:
            bad += 1
            outcome = "cannot_tell"
        votes.append({"grader": grade["grader"], "verdict": outcome, "reason": worst.get("reason", ""), "quotes": worst.get("quotes", [])})
    return votes, bad


def file_under_right_packet(entries, sources):
    moved = []
    for entry in entries:
        quotes = [q for v in entry["verdicts"] for q in map(squash, v.get("quotes", [])) if len(q) >= SHORTEST_QUOTE]
        if not quotes:
            continue
        fit = {packet: sum(q in text for q in quotes) / len(quotes) for packet, text in sources.items()}
        matches = [packet for packet, share in fit.items() if share >= 0.9]
        if fit.get(entry["packet"], 0) < 0.5 and len(matches) == 1:
            moved.append(f"{entry['grader']}: {entry['packet']} -> {matches[0]}")
            entry["packet"] = matches[0]
    return moved


def command_score(args):
    key = json.loads(Path(args.key).read_text())
    cases = {c["id"]: c for c in load_cases(args.cases)}
    sources = {packet: squash((Path(args.packets) / f"{packet}.md").read_text()) for packet in key}
    entries = [entry for path in args.grades for entry in json.loads(Path(path).read_text())]
    moved = file_under_right_packet(entries, sources)
    grades = {}
    for entry in entries:
        grades.setdefault(entry["packet"], []).append(entry)
    rows, bad_quotes, missing = [], 0, []
    for packet, info in key.items():
        source = sources[packet]
        for criterion in info["criteria"]:
            votes, bad = checked_votes(packet, criterion, grades.get(packet, []), source)
            bad_quotes += bad
            passes = sum(v["verdict"] == "pass" for v in votes)
            complete = len(votes) >= args.graders
            if not complete:
                missing.append(f"{packet}/{criterion}")
            rows.append({**{k: info[k] for k in ("case", "arm", "run")}, "packet": packet, "criterion": criterion, "kind": "graded",
                         "passed": complete and passes * 2 > len(votes), "split": 0 < passes < len(votes), "votes": votes})
        if info["arm"] != "baseline":
            result_path = Path(args.runs_dir) / info["arm"] / info["case"] / info["run"] / "result.json"
            for name, passed in process_checks(cases[info["case"]], json.loads(result_path.read_text()), args.skill).items():
                rows.append({**{k: info[k] for k in ("case", "arm", "run")}, "packet": packet, "criterion": name, "kind": "process",
                             "passed": bool(passed), "split": False, "votes": []})
    Path(args.out).write_text(json.dumps(rows, indent=1))
    for arm in sorted({r["arm"] for r in rows}):
        mine = [r for r in rows if r["arm"] == arm]
        totals = [f"{sum(r['passed'] for r in mine if r['kind'] == kind)}/{sum(r['kind'] == kind for r in mine)} {kind}" for kind in ("graded", "process")]
        print(f"\n{arm}: passed {', '.join(totals)}")
        for case_id in sorted({r["case"] for r in mine}):
            line = []
            for run in sorted({r["run"] for r in mine if r["case"] == case_id}):
                misses = [r["criterion"].split(" ")[0] + ("*" if r["split"] else "") for r in mine if r["case"] == case_id and r["run"] == run and not r["passed"]]
                line.append(f"run {run}: " + ("all pass" if not misses else "FAIL " + ",".join(misses)))
            print(f"  {case_id:28}" + " | ".join(line))
    print(f"\nsplit votes (*): {sum(r['split'] for r in rows)}   passes thrown out for a bad quote: {bad_quotes}   criteria without {args.graders} graders, counted as failed: {len(missing)}")
    if missing:
        print("  " + ", ".join(missing[:20]))
    if moved:
        print(f"grades filed under the wrong packet name and moved to the packet their quotes come from: {len(moved)}\n  " + ", ".join(moved))
    return 0


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True)
    run = commands.add_parser("run")
    run.add_argument("--cases", nargs="+", default=[str(ROOT / "tests" / "cases")])
    run.add_argument("--only", nargs="*")
    run.add_argument("--arms", nargs="+", default=["skill", "baseline"], choices=["skill", "baseline", "weak"])
    run.add_argument("--runs", type=int, default=3)
    run.add_argument("--skill", default=str(ROOT / "skill"))
    run.add_argument("--weak", default=str(ROOT / "tests" / "weakened"))
    run.add_argument("--out", required=True)
    run.add_argument("--parallel", type=int, default=6)
    run.add_argument("--quiet", action="store_true")
    run.set_defaults(call=command_run)
    smoke = commands.add_parser("smoke")
    smoke.add_argument("--skill", default=str(ROOT / "skill"))
    smoke.add_argument("--runs", type=int, default=3)
    smoke.add_argument("--out", required=True)
    smoke.set_defaults(call=command_smoke)
    pack = commands.add_parser("pack")
    pack.add_argument("--cases", nargs="+", default=[str(ROOT / "tests" / "cases")])
    pack.add_argument("--common", default=str(ROOT / "tests" / "common.json"))
    pack.add_argument("--runs-dir", required=True)
    pack.add_argument("--skill", default=str(ROOT / "skill"))
    pack.add_argument("--out", required=True)
    pack.add_argument("--key", required=True)
    pack.add_argument("--seed", type=int, required=True)
    pack.set_defaults(call=command_pack)
    score = commands.add_parser("score")
    score.add_argument("--cases", nargs="+", default=[str(ROOT / "tests" / "cases")])
    score.add_argument("--key", required=True)
    score.add_argument("--packets", required=True)
    score.add_argument("--grades", nargs="+", required=True)
    score.add_argument("--graders", type=int, default=2)
    score.add_argument("--runs-dir", required=True)
    score.add_argument("--skill", default=str(ROOT / "skill"))
    score.add_argument("--out", required=True)
    score.set_defaults(call=command_score)
    args = parser.parse_args()
    sys.exit(args.call(args))


if __name__ == "__main__":
    main()
