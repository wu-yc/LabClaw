#!/usr/bin/env python3
"""Check that every LabClaw skill can be loaded and points only to files that exist.

Usage: python3 tools/check_skills.py        (needs PyYAML)

Exits with status 1 and one line per problem if anything is wrong.
"""
import ast
import re
import shutil
import subprocess
import sys
import warnings
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME = re.compile(r"^[a-z0-9]+(?:[-_][a-z0-9]+)*$")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
# Paths such as references/api.md or scripts/run.py, but not a/b/scripts/run.py or URLs.
BUNDLED = re.compile(
    r"(?<![\w/.\-}])(?:\./|\{baseDir\}/)?((?:references?|scripts|assets|test_data)/[\w./\-]*\.[A-Za-z]\w*)"
)
# Paths that only work inside another repository's layout, such as skills/<name>/... or scientific-packages/<name>/...
REPO_LAYOUT = re.compile(r"(?<![\w/.\-])(?:skills|scientific-[a-z]+|document-skills)/[a-z][\w\-]*/[\w./\-]*")
# Companion documents named in capitals, such as `REFERENCE.md`.
COMPANION = re.compile(r"`([A-Z][A-Z_]+\.md)`")
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s#]+\.\w+)(?:#[^)\s]*)?\)")
README_LINK = re.compile(r"\]\((skills/[^)\s]+)\)")
# Files the skill tells the user to create in their own project, or files of another package.
NOT_BUNDLED = {line.split("#")[0].strip() for line in (ROOT / "tools/not_bundled.txt").read_text().splitlines()} - {""}

problems = []


def problem(path, text):
    problems.append(f"{path.relative_to(ROOT)}: {text}")


def check_frontmatter(skill_md, names):
    match = FRONTMATTER.match(skill_md.read_text(encoding="utf-8"))
    if not match:
        return problem(skill_md, "no YAML frontmatter, so agents skip this skill")
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as err:
        return problem(skill_md, f"frontmatter is not valid YAML: {' '.join(str(err).split())}")
    if not isinstance(meta, dict):
        return problem(skill_md, "frontmatter is not a set of key: value lines")
    name, description = meta.get("name"), meta.get("description")
    if name != skill_md.parent.name:
        problem(skill_md, f"name {name!r} differs from the folder name")
    if not isinstance(name, str) or not NAME.match(name) or len(name) > 64:
        problem(skill_md, f"name {name!r} is not a valid slug of at most 64 characters")
    elif name in names:
        problem(skill_md, f"name {name!r} is already used by {names[name].relative_to(ROOT)}")
    else:
        names[name] = skill_md
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        problem(skill_md, "description must be text of 1 to 1024 characters")


def check_references(skill_dir):
    for doc in sorted(skill_dir.rglob("*.md")):
        text = doc.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            targets = {t.rstrip(".") for t in BUNDLED.findall(line)}
            if doc.name == "SKILL.md":
                targets |= set(LINK.findall(line))
            for target in sorted(targets):
                if f"{skill_dir.name}:{target}" in NOT_BUNDLED:
                    continue
                if not (skill_dir / target).exists() and not (doc.parent / target).exists():
                    problem(doc, f"line {number} points to {target}, which does not exist")
            for target in REPO_LAYOUT.findall(line):
                problem(doc, f"line {number} uses {target}, a path that depends on where skills are installed")
            for target in set(COMPANION.findall(line)) - {"SKILL.md", "README.md"}:
                if f"{skill_dir.name}:{target}" not in NOT_BUNDLED and not any(skill_dir.rglob(target)):
                    problem(doc, f"line {number} names {target}, which does not exist")


def check_scripts(skill_dir):
    for path in sorted(p for p in skill_dir.rglob("*") if p.is_file()):
        if path.suffix == ".py":
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    ast.parse(path.read_text(encoding="utf-8"), str(path))
            except SyntaxError as err:
                problem(path, f"Python syntax error on line {err.lineno}: {err.msg}")
            continue
        command = None
        if path.suffix == ".mjs":
            command = ["node", "--check", str(path)]
        elif path.suffix == ".sh" or path.read_bytes()[:11] == b"#!/bin/bash":
            command = ["bash", "-n", str(path)]
        if command and shutil.which(command[0]):
            run = subprocess.run(command, capture_output=True, text=True)
            if run.returncode:
                problem(path, f"syntax error: {run.stderr.strip()[:200]}")


def check_readme(readme, skill_files):
    text = readme.read_text(encoding="utf-8")
    links = set(README_LINK.findall(text))
    for link in sorted(links):
        if not (ROOT / link).exists():
            problem(readme, f"links to {link}, which does not exist")
    for skill_md in skill_files:
        if skill_md.relative_to(ROOT).as_posix() not in links:
            problem(readme, f"does not list {skill_md.parent.relative_to(ROOT)}")
    counts = {"skills": len(skill_files)}
    for skill_md in skill_files:
        domain = skill_md.parent.parent.name
        counts[domain] = counts.get(domain, 0) + 1
    if f"badge/skills-{len(skill_files)}-" not in text:
        problem(readme, f"skill badge does not say {len(skill_files)}")
    for domain, count in counts.items():
        if domain != "skills" and not re.search(rf"\]\(skills/{domain}/\) \| \*\*{count}\*\* \|", text):
            problem(readme, f"overview table does not say {count} for {domain}")


def main():
    names = {}
    skill_files = sorted(SKILLS.rglob("SKILL.md"))
    for skill_md in skill_files:
        if len(skill_md.relative_to(SKILLS).parts) != 3:
            problem(skill_md, "should be at skills/<domain>/<name>/SKILL.md")
        check_frontmatter(skill_md, names)
        check_references(skill_md.parent)
        check_scripts(skill_md.parent)
    for readme in ("README.md", "README.zh-CN.md"):
        check_readme(ROOT / readme, skill_files)
    for junk in ROOT.rglob(".DS_Store"):
        problem(junk, "should not be committed")
    print("\n".join(problems))
    print(f"{len(skill_files)} skills checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
