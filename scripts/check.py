#!/usr/bin/env python3
"""Repository checks for EverySprint. Standard library only, no network access.

Checks:
  1. JSON manifests parse and agree on the version.
  2. Every SKILL.md and agent file has front matter with name and description, and
     every front matter value (commands included) is safe for a strict YAML parser.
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


def front_matter(p: Path) -> dict[str, str]:
    text = p.read_text()
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def yaml_problem(value: str) -> str | None:
    """Say why a strict YAML parser would reject or misread a one-line string value."""
    if value.startswith('"'):
        try:
            json.loads(value)  # a JSON string is also a valid double-quoted YAML string
        except json.JSONDecodeError:
            return "has broken double quotes"
        return None
    if value.startswith("'"):
        return None if re.fullmatch(r"'(?:[^']|'')*'", value) else "has broken single quotes"
    if ": " in value or value.endswith(":"):
        return "contains an unquoted colon"
    if " #" in value:
        return "contains an unquoted comment sign"
    if value[:1] in set("[]{}&*!|>%@`#,") or value[:2] in {"- ", "? "}:
        return "starts with a YAML symbol and is not quoted"
    return None


def check_yaml_values() -> None:
    files = [p for d, g in (("skills", "*/SKILL.md"), ("commands", "*.md"), ("agents", "*.md")) for p in (ROOT / d).glob(g)]
    for p in sorted(files):
        for key, value in front_matter(p).items():
            problem = yaml_problem(value)
            if problem:
                err(f"{p.relative_to(ROOT)}: '{key}' {problem}")


def check_front_matter() -> None:
    for p in list((ROOT / "skills").glob("*/SKILL.md")) + list((ROOT / "agents").glob("*.md")):
        fm = front_matter(p)
        rel = p.relative_to(ROOT)
        if not fm.get("name") or not fm.get("description"):
            err(f"{rel}: front matter needs name and description")
        elif p.name == "SKILL.md" and fm["name"] != p.parent.name:
            err(f"{rel}: name '{fm['name']}' does not match folder")
        elif len(fm["description"]) > 1024:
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
    check_yaml_values()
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
