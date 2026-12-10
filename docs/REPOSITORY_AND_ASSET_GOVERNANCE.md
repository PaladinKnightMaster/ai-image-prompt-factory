# Repository and Asset Governance

**Authorization:** `AIPF-MASTER-STRATEGY-AND-ECOSYSTEM-CONSOLIDATION-01`  
**Related:** [Master strategy](AIPF_MASTER_STRATEGY.md) · [Product architecture](AIPF_PRODUCT_ARCHITECTURE.md) · [AGENTS.md](../AGENTS.md)

This document defines durable governance for repositories, worktrees, evidence, publication, and cleanup. Detailed absolute filesystem inventories stay in **private** custody.

---

## Repository responsibilities

| Repository | Responsibility |
|---|---|
| **Main public product repo** (`ai-image-prompt-factory`) | Product code, knowledge packs, recipes, skills, public docs, public website generator, experiment *definitions* suitable for the public tree |
| **Private provenance repo** (`aipf-exp-provenance`) | Remote EXP checkpoint refs and related private provenance administration — not a dumping ground for all research |
| **Private creative custody** (offline sibling packages) | Private gallery, CR gate packages, sealed operation evidence, private inventories |

Do **not** assume all scientific evidence must move into the provenance repository.  
Do **not** assume all private research belongs in the main repository.

---

## Production vs research boundaries

- `main` is stable and releasable.
- Substantial work uses scoped branches and preferably isolated worktrees.
- Sealed experimental definitions, fixtures, results, and synthesis are preserved across releases.
- Strategy docs set direction; they do not silently rewrite sealed evidence.

## Private vs public boundaries

- Private prompts, private images, absolute private paths, credentials, and unapproved provenance evidence must not appear in public repository documentation.
- Public docs may describe generic path conventions (`AIPF_Creative_Private/…`) without embedding machine-specific absolute paths.
- Public gallery publication requires eligibility + explicit owner authorization.

## Canonical resource ownership

- Prefer one canonical owner for each asset class (recipe, pack, skill, evidence package).
- Generated copies (wheels, staged skill installs, website `generated/`) are not canonical creative sources.
- Historical kits and private prompt collections may be **SOURCE_INSPIRATION** without becoming native capabilities.

---

## Worktree lifecycle

1. **Create** with a clear purpose, branch name, and expected closure.
2. **Execute** without mutating unrelated protected checkouts.
3. **Validate** and, when authorized, integrate via PR/merge.
4. **Close** — after merge, a clean worktree becomes a **reviewable cleanup candidate**.
5. **Cleanup** only after owner authorization and evidence that unique assets are preserved.

### Classification vocabulary (for inventories)

`ACTIVE_RETAIN` · `PROTECTED_RETAIN` · `MERGED_CLEAN_REMOVAL_CANDIDATE` · `MERGED_WITH_UNIQUE_ARTIFACTS` · `UNMERGED_REVIEW_REQUIRED` · `DIRTY_REVIEW_REQUIRED` · `DETACHED_HEAD_REVIEW_REQUIRED` · `ARCHIVE_CANDIDATE` · `STALE_REGISTRATION_REVIEW_REQUIRED` · `UNKNOWN_RETAIN`

### Cleanup eligibility (merged clean candidates)

Before removal, verify:

- Relevant commits remain reachable from retained references.
- Intended changes are integrated or otherwise preserved.
- No unique untracked or ignored assets require retention.
- No active research or process depends on the worktree.
- Sealed evidence exists elsewhere when needed.
- Removal will not invalidate active resource references.

**Never** automatically delete unmerged or dirty worktrees.  
Do not treat `git clean -fdx`, `git reset --hard`, force worktree removal, or broad recursive deletion as normal cleanup.

---

## Temporary artifact lifecycle

Disposable: pytest caches, ephemeral venvs used only for one-off integration, regenerated website outputs that can be rebuilt, disposable tmp logs.  
Evidence-bearing (retain until reviewed): sealed packages, rollback archives, accepted gallery originals, release wheels needed for reproduction, prompt/image pairs tied to admissions.

## Evidence preservation

- Prefer references and manifests over duplicating entire sealed trees into every new evidence package.
- Distinguish missing-but-recoverable, missing-and-not-recoverable, existing-but-unlinked, incorrectly classified, outdated docs, intentionally private, and not applicable.

## Release artifact retention

- Retain tagged release identities and checksums.
- Local release-candidate preparation must not silently alter sealed candidate identities after owner review begins.
- Do not publish tags/PyPI/Pages product bumps without the authorized release operation.

## Prompt and image provenance

- Keep prompt ↔ image correspondence explicit.
- Do not rewrite historical prompts to match later packs.
- Do not treat differently encoded images as byte-identical duplicates.

## Public publication approval

Requires private acceptance (when applicable), eligibility review, and explicit owner authorization. See [Public Gallery and Prompt Library](PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md).

## Cleanup approval

Cleanup plans must list exact targets, commands, risk class, backups, and post-action verification. No wildcard deletion of unresolved sets. Execution requires separate owner authorization.

## Backup and recovery

- Backups for cleanup must live outside affected directories when practical.
- Git bundles do **not** preserve uncommitted or ignored files.
- Another disposable worktree is **not** a sufficient backup for unique assets.
- Recovery manifests should record identities to restore and verification hashes for unique keepers.

## Documentation authority

See authority table in [Master strategy](AIPF_MASTER_STRATEGY.md). Prefer concise pointers from agent entry points; do not paste the full strategy into every skill file.

## Agent handoff responsibility

- Update session handoff only when authorized for that operational document.
- Do not use handoff as the only long-term strategy record.
- Future agents must re-verify live git identities before executing gates.
