#!/usr/bin/env python3
"""Repository checks for EverySprint. Standard library only, no network access.

Checks:
  1. JSON manifests parse and agree on the version.
  2. Every skill, command, and agent file has front matter that any YAML parser reads
     the same way, with the fields it needs.
  3. Every relative Markdown link in source files resolves.
  4. Generated skills and commands are up to date (runs build.py --check).
  5. No banned content: local machine paths or likely secrets.

Usage:
    python3 scripts/check.py
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIRS = ["stages", "tracks", "templates", "guides", "agents", "adapters", "examples", "skills"]
ROOT_DOCS = ["README.md", "WORKFLOW.md", "AGENTS.md", "GEMINI.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "CODE_OF_CONDUCT.md"]

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BANNED = [
    (re.compile(r"/Users/[A-Za-z0-9_-]+/"), "local macOS path"),
    (re.compile(r"/home/[A-Za-z0-9_-]+/(?!\.)"), "local Linux path"),
    (re.compile(r"(?i)\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16})\b"), "possible secret"),
    (re.compile(r"postgres(?:ql)?://[^\s:@]+:[^\s@<]+@"), "connection string with a password"),
]

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def source_files(suffix: str = ".md") -> list[Path]:
    files = [ROOT / f for f in ROOT_DOCS if (ROOT / f).exists()]
    for d in SOURCE_DIRS:
        files += sorted((ROOT / d).rglob(f"*{suffix}"))
    return files


def check_manifests() -> None:
    versions = {}
    for rel in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "gemini-extension.json"]:
        p = ROOT / rel
        try:
            data = json.loads(p.read_text())
        except Exception as e:  # noqa: BLE001
            err(f"{rel}: invalid JSON ({e})")
            continue
        if rel.endswith("marketplace.json"):
            versions[rel] = data["plugins"][0].get("version")
        else:
            versions[rel] = data.get("version")
    if len(set(versions.values())) != 1:
        err(f"manifest versions differ: {versions}")


UNSAFE_CHARS = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029\ud800-\udfff\ufeff\ufffe\uffff]")
QUOTED = re.compile(r'"((?:[^"\\]|\\["\\])*)"')
FIELDS = {"name", "description", "tools", "argument-hint"}
NOT_STRINGS = {"null", "true", "false", "yes", "no", "on", "off", "y", "n"}


def front_matter_value(raw: str) -> tuple[str, str | None]:
    """Decode one value. Returns the text and, if the value is not allowed, the reason."""
    if UNSAFE_CHARS.search(raw):
        return raw, "contains a tab, control, or invalid character"
    if raw.startswith('"'):
        m = QUOTED.fullmatch(raw)
        if not m:
            return "", 'has broken double quotes or an escape other than \\" and \\\\'
        value = re.sub(r"\\(.)", r"\1", m.group(1))
        return value, None if value.strip() else "is empty"
    if not raw:
        return "", "is empty"
    if not raw[0].isalpha() or raw.lower() in NOT_STRINGS:
        return raw, "is not plain text for a YAML parser; put it in double quotes"
    if re.search(r":( |$)| #", raw):
        return raw, "contains a colon or comment sign; put it in double quotes"
    return raw, None


def parse_front_matter(text: str) -> tuple[dict[str, str], list[str]]:
    """Read front matter as a small, strict subset of YAML, and list what breaks it.

    Allowed: one `key: value` per line, each key once and listed in FIELDS. A value is plain text that every
    YAML parser reads as the same string, or double-quoted text with only \\" and \\\\ escapes.
    """
    m = re.match(r"---\n(.*?)\n---(?:\n|$)", text, flags=re.S)
    if not m:
        return {}, ["front matter is missing or not closed"]
    fm: dict[str, str] = {}
    problems = []
    for line in m.group(1).split("\n"):
        field = re.fullmatch(r"([A-Za-z][\w-]*):(?: +(.*?))? *", line)
        if not field:
            problems.append(f"front matter line is not 'key: value': {line!r}")
            continue
        key, raw = field.group(1), field.group(2) or ""
        if key not in FIELDS:
            problems.append(f"'{key[:40]}' is not a supported field; add it to FIELDS in check.py if it should be")
        if key in fm:
            problems.append(f"'{key}' appears twice")
        fm[key], problem = front_matter_value(raw)
        if problem:
            problems.append(f"'{key}' {problem}")
    return fm, problems


def check_front_matter() -> None:
    files = [p for d, g in (("skills", "*/SKILL.md"), ("commands", "*.md"), ("agents", "*.md")) for p in (ROOT / d).glob(g)]
    for p in sorted(files):
        rel = p.relative_to(ROOT)
        fm, problems = parse_front_matter(p.read_text())
        for problem in problems:
            err(f"{rel}: {problem}")
        required = ["description"] if rel.parts[0] == "commands" else ["name", "description"]
        missing = [key for key in required if key not in fm]
        if missing:
            err(f"{rel}: front matter needs {' and '.join(missing)}")
            continue
        if p.name == "SKILL.md" and fm["name"] != p.parent.name:
            err(f"{rel}: name '{fm['name']}' does not match folder")
        if len(fm["description"]) > 1024:
            err(f"{rel}: description longer than 1024 characters")


def check_links() -> None:
    for p in source_files():
        text = p.read_text()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in LINK.finditer(text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            if not (p.parent / path).resolve().exists():
                err(f"{p.relative_to(ROOT)}: broken link -> {target}")


def check_banned() -> None:
    files = [f for f in ROOT.rglob("*") if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".json", ".toml", ".py", ".yml", ".yaml", ".txt"}]
    for p in files:
        if p.name == "check.py":
            continue
        text = p.read_text(errors="ignore")
        for rx, label in BANNED:
            if rx.search(text):
                err(f"{p.relative_to(ROOT)}: {label}")


def check_generated() -> None:
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--check"], capture_output=True, text=True)
    if r.returncode != 0:
        err(r.stderr.strip() or "generated files are stale")


def main() -> int:
    check_manifests()
    check_front_matter()
    check_links()
    check_banned()
    check_generated()
    if errors:
        print(f"{len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
