# Agent and Developer Operating Contract

AI Image Prompt Factory (AIPF) is a research-driven creative image intelligence system: an agentic image-prompt engineering, transformation, cultural/art reasoning, empirical evaluation, skill, and gallery ecosystem. The Git repository and its committed artifacts are the canonical shared project state across ChatGPT IDEA_POOL, ChatGPT Work, Codex, local development, future agents, and GitHub. Prior conversation memory is advisory, never authoritative.

**What AIPF is:** see the durable [Master Product Strategy](docs/AIPF_MASTER_STRATEGY.md). **Architecture (implemented vs proposed):** [Product Architecture](docs/AIPF_PRODUCT_ARCHITECTURE.md). **Prioritized direction:** [Development Roadmap](docs/AIPF_DEVELOPMENT_ROADMAP.md). **How creative work should proceed:** [Creative Research Workflow](docs/CREATIVE_RESEARCH_WORKFLOW.md). **Repositories, assets, and cleanup:** [Repository and Asset Governance](docs/REPOSITORY_AND_ASSET_GOVERNANCE.md). **Public gallery intent:** [Public Gallery and Prompt Library](docs/PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md).

Before substantial work, read [current state](docs/PROJECT_STATE.md), [capability roadmap](docs/ROADMAP.md), [decision index](docs/DECISIONS.md), and [session handoff](docs/SESSION_HANDOFF.md). Re-verify live production HEAD, tags, and package version before release claims. Inspect the relevant code, evidence, and Git history before making claims. The runtime contract remains in [SKILL.md](SKILL.md); module authoring guidance remains in [docs/CONTRIBUTING_MODULES.md](docs/CONTRIBUTING_MODULES.md).

**Active development priority (strategy):** Owner-approved [Master Strategy](docs/AIPF_MASTER_STRATEGY.md) and [Creative Capability & Skill Strategy](docs/AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) (AIPF-CCSE). Prefer converting creative research into reusable capabilities, knowledge, and accessible skills over indefinite sequential CR gallery production. Distinguish Creative Research (CR) from scientific Experiments (EXP); use the smallest justified enhancement layer; discover existing capabilities (`aipf capabilities`) before implementing new ones. Preserve private/public boundaries. Ordinary CR expansion is suspended pending owner next-stage authorization. First creative-skill pilot source package: [skills/aipf-fairytale-noir](skills/aipf-fairytale-noir/README.md) (Fairytale Noir `0.1.2`). Native StylePack foundation: `fairytale_noir_foundation@1.0.0` (see [docs/STYLEPACKS.md](docs/STYLEPACKS.md)). Do not implement additional packs, skills, engine changes, deferred items (including CR-026), gallery publication, EXP advancement, or workspace cleanup without explicit authorization. Do not treat unverified runtime discovery or visual effectiveness as already proven.

## Branch and evidence discipline

- `main` is stable and releasable. Use scoped branches for substantial work. Never force-push `main` or silently rewrite history.
- Preserve committed experimental definitions, fixtures, result records, provenance bindings, and synthesis across empirical releases.
- Preregister comparisons where applicable; freeze fixtures and review rules before seeing results. Do not reroll ordinary failures away or change outcomes after reveal.
- Judge score quality and provenance quality separately. Gather evidence before changing compiler behavior, pattern confidence, or golden cases.

## Knowledge and architecture invariants

- Separate historical evidence, interpretation, and prompt implication. Preserve uncertainty, cite sources for factual era/art claims, and never fabricate historical certainty.
- Respect the distinct behavior of `strict_reconstruction`, `historically_informed`, `period_drama`, and `fantasy_hybrid`.
- Use progressive disclosure and one source of truth. Compose route and knowledge modules instead of duplicating prompt libraries.
- Explicit user instructions outrank defaults. Keep reference-image roles isolated as permission boundaries.
- Keep era, art method, artifact form/state, and transformation route separable. Use a structured internal specification and a readable final prompt.
- Let evaluation and gallery cases consume shared case/evidence data. Evaluate semantic, aesthetic, historical/cultural, material, identity, and technical dimensions independently.

## Validation and handoff

From the repository root, run `python -m pytest -q` and `python scripts/validate_repo.py` for a full change. The validator regenerates some checked-in case and regression artifacts; inspect the diff afterward and do not commit unrelated changes. CI runs these same commands. For module changes, follow [docs/CONTRIBUTING_MODULES.md](docs/CONTRIBUTING_MODULES.md).

### SESSION_HANDOFF policy

Update [docs/SESSION_HANDOFF.md](docs/SESSION_HANDOFF.md) **only when authorized** for that operation. When the handoff is protected or excluded, preserve it unchanged and provide a **proposed operational-state delta** in private evidence or the operation report instead. Explicit operation-specific restrictions take precedence over this generic guidance. Keep authorized updates concise; Git history is the detailed log.

### Remote-action authorization ladder

Local commit ≠ remote push ≠ PR creation ≠ merge ≠ tagging / artifact publication / unrelated deployment. Inspect automatic CI/CD side effects before remote actions. Do not treat authorization for one step as blanket permission for later steps. See [Repository and Asset Governance](docs/REPOSITORY_AND_ASSET_GOVERNANCE.md) and [Master Strategy](docs/AIPF_MASTER_STRATEGY.md).