#!/usr/bin/env python3
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skill"
TARGET = ROOT / "dist" / "promptly.zip"
UPLOAD_FIELDS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")
LONGEST_DESCRIPTION = 1024
ONLY_WHEN_TYPED = " Never start it for any other request, even one about writing or improving a prompt."


def upload_version(text):
    header, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    kept = []
    for line in header.splitlines():
        field, _, value = line.partition(": ")
        if field not in UPLOAD_FIELDS:
            continue
        if field == "description":
            value += ONLY_WHEN_TYPED
            if len(value) > LONGEST_DESCRIPTION:
                sys.exit(f"The description has {len(value)} characters. The limit is {LONGEST_DESCRIPTION}.")
        kept.append(f"{field}: {value}")
    return "---\n" + "\n".join(kept) + "\n---\n" + body


def main():
    TARGET.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(TARGET, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(SKILL.rglob("*")):
            relative = path.relative_to(SKILL)
            if not path.is_file() or {".cache", "__pycache__"} & set(relative.parts):
                continue
            name = f"promptly/{relative.as_posix()}"
            if relative.as_posix() == "SKILL.md":
                archive.writestr(name, upload_version(path.read_text(encoding="utf-8")))
            else:
                archive.write(path, name)
        count = len(archive.namelist())
    print(f"Wrote {TARGET.relative_to(ROOT)}: {count} files, {TARGET.stat().st_size // 1024} KB. Upload it at https://claude.ai/customize/skills/yours")


if __name__ == "__main__":
    main()
