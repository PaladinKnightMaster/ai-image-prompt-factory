# Agent Skill Installation

Make AIPF discoverable to Agent Skills hosts (Cursor / compatible clients) **without** coordinator-supplied absolute repository paths.

## Distinctions

| Stage | Meaning |
| --- | --- |
| Skill installation | Files land in a host skill directory |
| Host discovery / visibility | The host lists the skill (e.g. Customize → Skills) |
| Explicit named invocation | User types `/ai-image-prompt-factory` or `/aipf-fairytale-noir` |
| Contextual automatic invocation | Host/agent selects the skill from description alone |
| Engine execution | `aipf` CLI validate/compile |
| Portable FN execution | Skill-authored prompt with `SKILL_AUTHORED_PROMPT` |

Python `pip install` does **not** register Agent Skills with Cursor.

## Canonical sources

| Skill | Canonical path | Role |
| --- | --- | --- |
| `ai-image-prompt-factory` | `skills/ai-image-prompt-factory/` | Host-installable general entry point |
| `aipf-fairytale-noir` | `skills/aipf-fairytale-noir/` | Portable FN pilot 0.1.2 |
| Root runtime contract | `SKILL.md` (repository root) | In-checkout full compiler contract |

Do not edit installed copies under `.agents/skills/` as authoritative sources. Change canonical trees, then reinstall.

## Engine-enabled path (project-local)

From an AIPF checkout with the package available:

```bash
# inspect plan (no writes)
aipf skills install --dry-run --project-root .

# install into .agents/skills/ (preferred shared Cursor + Agents path)
aipf skills install --project-root .

aipf skills status --project-root .
```

Then open a **fresh** Agent chat in that project. Confirm skills appear under Customize → Skills. Invoke with `/ai-image-prompt-factory` or ask for an image prompt naturally.

Engine location inside the skill uses PATH / `python -m aipf.cli` / open-workspace checkout detection — not absolute paths.

## Portable FN path

```bash
aipf skills install aipf-fairytale-noir --project-root .
```

Or copy `skills/aipf-fairytale-noir/` into another project's `.agents/skills/aipf-fairytale-noir/` (keep relative `references/`).

Without an AIPF engine, use Path B and label `SKILL_AUTHORED_PROMPT`. Do not claim native compile receipts.

## Safety

- Default destination is **project-relative** `.agents/skills`.
- `--dry-run` prints the plan.
- Unmanaged collisions refuse without `--force`.
- `aipf skills uninstall` removes **installer-managed** directories only (marker `.aipf-skill-install.json`).
- Do not install into `~/.agents/skills` or `~/.cursor/skills` unless the owner separately approves a user-global install.

Installed managed copies are gitignored by default (see `.gitignore`).

## Host limitations

Cursor Task / cloud subagents may **not** inherit the editor's full skill-discovery environment. Treat automatic discovery as verified only when observed in a fresh host session. Explicit named `/` invocation can still succeed after installation.
