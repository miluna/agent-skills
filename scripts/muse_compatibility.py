#!/usr/bin/env python3
"""Generate skill.yaml (Muse variant) from the frontmatter of every skills/*/SKILL.md.

Usage:
    python scripts/muse_compatibility.py           # write/update skill.yaml files
    python scripts/muse_compatibility.py --check   # exit 1 if any skill.yaml is out of date

`category` and `include_in_prompt` are manual decisions: they are preserved from an
existing skill.yaml, and new skills get DEFAULT_CATEGORY / False until edited by hand.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"
CATEGORIES = {
    "Work and knowledge", "Business", "Communication", "Finance", "Shopping",
    "Media", "Home", "Creation", "Writing", "Privacy", "Personal planning",
    "Learning and customization", "Health and fitness", "Travel and local plans",
}
DEFAULT_CATEGORY = "Work and knowledge"
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)


def first_heading(body: str) -> str | None:
    """First H1 outside fenced code blocks."""
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence and line.startswith("# "):
            return line[2:].strip()
    return None


def humanize(name: str) -> str:
    return name.replace("-", " ").title()


def load_yaml_mapping(text: str, path: Path, errors: list[str]) -> dict:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        errors.append(f"{path}: invalid YAML: {exc}")
        return {}
    if data is None:
        return {}
    if not isinstance(data, dict):
        errors.append(f"{path}: expected a YAML mapping")
        return {}
    return data


def build(skill_md: Path) -> tuple[dict, list[str]]:
    errors: list[str] = []
    match = FRONTMATTER.match(skill_md.read_text(encoding="utf-8"))
    if not match:
        return {}, [f"{skill_md}: missing frontmatter"]
    front = load_yaml_mapping(match.group(1), skill_md, errors)
    if errors:
        return {}, errors
    name, description = front.get("name"), front.get("description")
    if not isinstance(name, str) or not name.strip():
        errors.append(f"{skill_md}: frontmatter needs a string name")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{skill_md}: frontmatter needs a string description")
    if errors:
        return {}, errors
    if not KEBAB.match(name):
        errors.append(f"{skill_md}: name '{name}' is not kebab-case")
    if name != skill_md.parent.name:
        errors.append(f"{skill_md}: name '{name}' != folder '{skill_md.parent.name}'")

    existing: dict = {}
    out = skill_md.with_name("skill.yaml")
    if out.exists():
        existing = load_yaml_mapping(out.read_text(encoding="utf-8"), out, errors)
        if errors:
            return {}, errors
    category = existing.get("category", DEFAULT_CATEGORY)
    if category not in CATEGORIES:
        errors.append(f"{out}: invalid category '{category}'")
    title = existing.get("title")
    if title is not None and not isinstance(title, str):
        errors.append(f"{out}: title must be a string")
    include_in_prompt = existing.get("include_in_prompt", False)
    if not isinstance(include_in_prompt, bool):
        errors.append(f"{out}: include_in_prompt must be true or false, not {include_in_prompt!r}")
    if errors:
        return {}, errors

    data = {
        "name": name.replace("-", "_"),
        "title": title or first_heading(match.group(2)) or humanize(name),
        "description": " ".join(description.split()),
        "category": category,
        "include_in_prompt": include_in_prompt,
    }
    return data, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="do not write, fail if out of date")
    args = parser.parse_args()

    skills = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skills:
        print(f"no skills found in {SKILLS_DIR}", file=sys.stderr)
        return 1

    failed = False
    for skill_md in skills:
        data, errors = build(skill_md)
        for e in errors:
            print("error:", e, file=sys.stderr)
        if errors or not data:
            failed = True
            continue
        out = skill_md.with_name("skill.yaml")
        text = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=10**6)
        current = out.read_text(encoding="utf-8") if out.exists() else None
        if args.check:
            if current != text:
                print("out of date:", out, file=sys.stderr)
                failed = True
        elif current != text:
            out.write_text(text, encoding="utf-8")
            print("written  ", out)
        else:
            print("unchanged", out)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
