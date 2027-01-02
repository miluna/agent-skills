#!/usr/bin/env python3
"""Generate gh-aw components from skills (source of truth: SKILL.md).

Each skill gets a colocated `<skill>-gh-aw.md` component next to its
SKILL.md, importable from a GitHub Agentic Workflow in another repo:

    imports:
      - miluna/agent-skills/skills/lean-swe-review/lean-swe-review-gh-aw.md@<tag-or-sha>

Usage:
    python3 scripts/gh_aw_shared.py           # regenerate components
    python3 scripts/gh_aw_shared.py --check   # fail if a component is stale
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def skills() -> list[str]:
    return sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))


def component_path(skill: str) -> Path:
    return ROOT / "skills" / skill / f"{skill}-gh-aw.md"


def render(skill: str) -> str:
    text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise SystemExit(f"skills/{skill}/SKILL.md has no frontmatter")
    _, _, body = text[4:].partition("\n---\n")
    if not body.strip():
        raise SystemExit(f"skills/{skill}/SKILL.md has an empty body")
    header = (
        "---\n"
        f"description: gh-aw component generated from skills/{skill}/SKILL.md. "
        "Do not edit by hand; run scripts/gh_aw_shared.py.\n"
        "---\n\n"
        f"<!-- Generated from skills/{skill}/SKILL.md by scripts/gh_aw_shared.py. -->\n\n"
    )
    return header + body.lstrip("\n")


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for skill in skills():
        target = component_path(skill)
        expected = render(skill)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != expected:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target.write_text(expected, encoding="utf-8")
            print(f"wrote {target.relative_to(ROOT)}")
    if stale:
        print("stale gh-aw components: " + ", ".join(stale), file=sys.stderr)
        print("run: python3 scripts/gh_aw_shared.py", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
