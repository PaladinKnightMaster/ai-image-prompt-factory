# AIPF Quick Start

Recommended first-use path for the consolidated product candidate.

## 1. Install the engine

**Wheel (engine + packaged knowledge + packaged skill sources):**

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# POSIX: source .venv/bin/activate
pip install ai-image-prompt-factory
```

**Source checkout (development):**

```bash
git clone https://github.com/PaladinKnightMaster/ai-image-prompt-factory.git
cd ai-image-prompt-factory
python -m venv .venv
pip install -e .[dev]
```

`pip install` does **not** register Agent Skills with Cursor. Continue to step 4.

## 2. Verify the engine

```bash
aipf capabilities --summary
aipf stylepacks
```

Expect EraPacks 14, StylePacks 1, ArtMethods 12, TransformationPacks 4. Default compiler 3.2.0; StylePack route 3.7.0.

## 3. Discover capabilities

```bash
aipf capabilities --find heian
aipf capabilities --heian-garment
aipf capabilities --find fairytale
```

Matching is casefold token/substring ranking, not semantic search.

## 4. Install Agent Skills into a project

From the project where you use Cursor/Agent Skills:

```bash
aipf skills install --dry-run
aipf skills install
aipf skills status
```

This copies skills into project-local `.agents/skills/`. On a wheel-only machine, skill sources come from the packaged `aipf/_skills` copy. `--source-root` still overrides when you have a checkout.

## 5. Invoke a skill in the agent host

Open a **fresh** Agent chat in that project. Prefer named invocation:

- `/ai-image-prompt-factory` — general engine-enabled authoring
- `/aipf-fairytale-noir` — Fairytale Noir (Path A compile when engine present; Path B portable otherwise)

Confirm Customize → Skills lists both. Contextual automatic invocation is **not** claimed as verified.

## 6. Provide an ordinary creative request

Example:

```text
A quiet cafe corner with one ceramic cup and morning sidelight.
No historical costume, no noir styling.
```

## 7. Understand the output classification

| Label | Meaning |
|---|---|
| `AIPF_COMPILED_PROMPT` | Produced by successful `aipf recipe compile` (has compiler version / prompt hash) |
| `SKILL_AUTHORED_PROMPT` | Portable skill prose; not natively validated |

## 8. Update or remove

```bash
aipf skills install --force   # refresh managed installs
aipf skills uninstall         # removes installer-managed dirs only
```

See [AGENT_SKILL_INSTALLATION.md](AGENT_SKILL_INSTALLATION.md) and [CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md).
