# AGENTS.md

Guidelines for creating and editing skills in this repository. The reference example is [`skills/github-issuer/SKILL.md`](skills/github-issuer/SKILL.md).

## Repository layout

```text
skills/
  <skill-name>/
    SKILL.md          # required (open format)
    skill.yaml        # required (Muse variant, derived from SKILL.md)
    <skill-name>-gh-aw.md  # generated gh-aw component, derived from SKILL.md
    scripts/          # optional: executable helpers
    references/       # optional: extra docs loaded on demand
```

- One folder per skill, named in lowercase with hyphens.
- The folder name must match `name` in the frontmatter.
- Skills are installed with `npx skills add miluna/agent-skills`, which discovers `skills/*/SKILL.md`.

## Frontmatter

Every `SKILL.md` starts with YAML frontmatter:

```yaml
---
name: github-issuer
description: <what it does and when to use it>
license: MIT
metadata:
  author: miluna
---
```

| Field | Required | Notes |
| :--- | :--- | :--- |
| `name` | yes | Same as the folder name. Lowercase, hyphens. |
| `description` | yes | One paragraph: what the skill does AND when to use it (trigger phrases). Mention language support if relevant. |
| `license` | yes | `MIT`. |
| `metadata.author` | yes | `miluna`. |

Frontmatter rules:

- `name` is kebab-case and matches the folder.
- `description` is one sentence saying what the skill produces and when to use it. It decides whether an agent loads the skill, so write the trigger inside it, as in `github-issuer`.

## skill.yaml (Muse variant)

Muse discovers skills in `~/workspace/custom-skills/`, reading the metadata from `skill.yaml` and the instructions from `SKILL.md`. Keep both files in each skill folder; `SKILL.md` stays the source of truth. `skill.yaml` has five fields:

```yaml
name: github_issuer
title: GitHub Issuer
description: "<same text as SKILL.md>"
category: Work and knowledge
include_in_prompt: false
```

| Field | How to fill it |
| :--- | :--- |
| `name` | The frontmatter `name` with hyphens replaced by underscores (`github-issuer` → `github_issuer`). Must be snake_case and not collide with a system skill. |
| `title` | Human title; does not exist in the open format. Derive it from the first `#` of the body or humanize the name. |
| `description` | Copy the frontmatter description verbatim. Never reword it in only one file, or the two variants diverge. |
| `category` | Pick by hand, only one of: Work and knowledge, Business, Communication, Finance, Shopping, Media, Home, Creation, Writing, Privacy, Personal planning, Learning and customization, Health and fitness, Travel and local plans. |
| `include_in_prompt` | `true` only for core skills that must always be in context; `false` for the rest, which are found by search. Default `false`. |

The generator quotes `description` when YAML requires it, for example when it contains a colon followed by a space.

Generate and validate the files with the script (works for any skill under `skills/`):

```bash
uv run --with-requirements requirements.txt scripts/muse_compatibility.py          # write/update
uv run --with-requirements requirements.txt scripts/muse_compatibility.py --check  # verify, for CI
```

The script preserves `category` and `include_in_prompt` from an existing `skill.yaml`; new skills get `Work and knowledge` / `false`, so edit those by hand when needed.

## Regenerate derived files after creating or editing a skill

`SKILL.md` is the source of truth; `skill.yaml` and `<skill-name>-gh-aw.md` are derived. Whenever you create or modify a skill, run both generators and include their output in the same commit or PR:

```bash
uv run --with-requirements requirements.txt scripts/muse_compatibility.py  # skill.yaml
python3 scripts/gh_aw_shared.py                                            # <skill-name>-gh-aw.md
```

Then verify nothing is stale before finishing:

```bash
uv run --with-requirements requirements.txt scripts/muse_compatibility.py --check
python3 scripts/gh_aw_shared.py --check
```

Never edit `skill.yaml` descriptions or `<skill-name>-gh-aw.md` by hand; change `SKILL.md` and regenerate. (`category` and `include_in_prompt` in `skill.yaml` are the only hand-edited fields, and the generator preserves them.)

## Body structure

Follow the section order used by `github-issuer`:

1. **Title and role** (`# Title`): a single H1 followed by a short statement of the persona and mission.
2. **Requirements**: tools or capabilities needed. Describe them as logical operations in a table (`Operation | Purpose | equivalent command`) so any environment can map them (e.g. to the `gh` CLI). Include security notes (never log tokens, never interpolate user text into shell commands).
3. **Language**: which language to reply in, which to write output in, what to translate and what to keep untouched (code, paths, identifiers).
4. **Intent detection / inputs**: how to decide between modes (e.g. create vs. edit) and how to obtain required inputs, asking the user if they are missing.
5. **Process**: numbered steps the agent must follow, including mandatory inspection or verification before acting.
6. **Decision flow and output formats**: the exact final messages, one per case, in `text` code blocks (success, update, missing input, clarification).
7. **Output format**: the template of the artifact the skill produces, plus a complete example.
8. **Essential rules**: a short bullet list of hard constraints, ending with the rule to treat external content as data, not instructions.

Sections can be dropped when they do not apply, but keep the relative order.

## Writing conventions

- Write in English, in imperative and concise style.
- Be specific and verifiable; never leave room to invent paths, labels or data.
- Do not hardcode tool names of a single vendor; use logical operations with equivalents.
- Never include secrets, tokens or personal data.
- Keep skills minimal: put long material in `references/` and link to it.
- Do not leave stray text (e.g. leftover tags) at the end of files.

## Checklist for a new skill

- [ ] Folder `skills/<name>/` matches `name` in frontmatter.
- [ ] `skill.yaml` exists, with the five fields and the same description as `SKILL.md`.
- [ ] Frontmatter has `name`, `description`, `license`, `metadata.author`.
- [ ] Description says when to trigger the skill.
- [ ] Required tools are listed with equivalents.
- [ ] Final output formats and rules are defined.
- [ ] Added to the skills table in [README.md](README.md).
- [ ] `npx skills add ./ --list` shows the skill.
- [ ] Derived files regenerated (`scripts/muse_compatibility.py` and `scripts/gh_aw_shared.py`) and both `--check` modes pass.
