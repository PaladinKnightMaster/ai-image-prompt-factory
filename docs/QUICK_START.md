# AIPF Quick Start

A first-use guide for people who want a usable image-generation prompt from an ordinary creative request.

AIPF is an **agentic creative intelligence factory and reusable image-authoring skill**. It helps develop sophisticated, coherent, research-informed prompts through artistic and professional knowledge, creative concept development, style and method intelligence, historical and material understanding, photography and composition, pose/gesture/garment expression, and reusable creative mechanisms. Optional structured authoring is available when you need recipes, validation, or reproducibility.

The underlying language model contributes contextual understanding and creative reasoning. AIPF contributes reusable specialist intelligence and appropriate creative workflows.

AIPF does **not** include an image-generation service. It produces a provider-ready prompt that you copy into a separately available image tool. Generated-image effectiveness is **not established**. Host automatic skill discovery is **not verified**.

This page is the public starting path. Advanced compiler, recipe, and research documentation remains available when you need it.

## A. What AIPF does

You describe the picture you want in ordinary language. AIPF helps turn that intention into a coherent prompt: subject, composition, materials, lighting, and any specialist direction the request actually needs.

Ordinary authoring follows the smallest sufficient path:

1. Understand and preserve your request.
2. Retrieve useful knowledge only when it adds value.
3. Develop a coherent prompt.
4. Review for contradictions and irrelevance.

You do **not** need to learn SemanticSpec, capability taxonomies, compiler internals, or repository governance to begin.

## B. What you need

Keep these four steps distinct:

| Step | What it means | Required to begin? |
|---|---|---|
| A. Obtain and install the creative skill | Install the public general skill into the **project you will chat in**, typically `.agents/skills/` | Yes, if the skill is not already present |
| B. Keep the installation project-scoped | Use the project folder you will open in the agent host | Yes, for host skill use |
| C. Install the optional AIPF engine and CLI | Python package that provides `aipf` and optional structured compile | Optional for ordinary authoring |
| D. Select or invoke the skill | In a supported host, name or select `/ai-image-prompt-factory` | Yes, where the host requires explicit selection |

- A computer with **Node.js 22.20.0 or later** is needed for the standard Skills CLI installation path, subject to the installer version in use.
- A computer with **Python 3.10 or later** is needed only for step C.
- An **Agent Skills-compatible host** is needed for step D. Cursor-style project installation is the documented workflow. Other hosts are not claimed as verified.
- A **separately available image-generation tool** is needed only if you want to turn the prompt into a picture. AIPF does not generate images as part of ordinary skill use.

You can start with a natural-language request. Structured compilation is optional.

## C. Install or access AIPF

AIPF is **not published on PyPI**. Do not use `pip install ai-image-prompt-factory`.

Python `pip install` also does **not** register Agent Skills with a host.

The **project** is the folder you will open in the agent host. Install the skill into that project's `.agents/skills/` directory, not into an unrelated folder.

### Standard creative skill installation (no Python or compiler required)

The recommended public path uses the standard Agent Skills CLI. It installs the **public general creative skill only**. It does **not** install the AIPF Python engine or compiler, specialist skills such as Fairytale Noir, or an offline AIPF package.

Requires **Node.js 22.20.0 or later**, subject to the installer version in use. From the project you will chat in:

```bash
npx skills add PaladinKnightMaster/ai-image-prompt-factory/skills/ai-image-prompt-factory -a cursor --copy
```

This current-source command installs `skills/ai-image-prompt-factory/` from the repository default branch into that project's `.agents/skills/ai-image-prompt-factory/`, including the skill's relative `references/` files.

Use the nested skill path shown above. Do **not** install from the repository root shorthand `PaladinKnightMaster/ai-image-prompt-factory`. The repository root contains a different development contract that currently shares the skill name `ai-image-prompt-factory`.

`--copy` is the documented Windows Cursor method. It writes a project-local copy and does not require symlink privileges.

For a reproducible install pinned to an accepted commit:

```bash
npx skills add https://github.com/PaladinKnightMaster/ai-image-prompt-factory/tree/<commit>/skills/ai-image-prompt-factory -a cursor --copy
```

Replace `<commit>` with the intended full commit SHA. Do not substitute the published `v3.4.0` tag merely because it is shorter; that tag is older than current `main`.

### Manual skill-only fallback

If the Skills CLI is unavailable:

1. Obtain the repository, for example by cloning it or downloading the source.
2. Copy `skills/ai-image-prompt-factory/` into the project you will chat in, as `.agents/skills/ai-image-prompt-factory/`.
3. Keep the skill's relative `references/` files with that folder.

Both skill-only paths install the general skill. Neither installs the AIPF engine. Ordinary direct authoring does not require the compiler.

### Optional engine and CLI from current source

Recommended when you want the `aipf` installer, packaged knowledge, or optional structured compile, and the latest skill text:

```bash
git clone https://github.com/PaladinKnightMaster/ai-image-prompt-factory.git
cd ai-image-prompt-factory
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- POSIX: `source .venv/bin/activate`

Then install from the checkout:

```bash
pip install .
```

### Published GitHub Release wheel

The tagged product release `v3.4.0` publishes a wheel and sdist on [GitHub Releases](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/releases/tag/v3.4.0). That wheel is a real published artifact. It is older than current `main`: it does not include later shared authoring guidance such as pose and gesture, and it shipped Fairytale Noir `0.1.2`. Prefer the current repository when you want the latest skill text.

```bash
pip install https://github.com/PaladinKnightMaster/ai-image-prompt-factory/releases/download/v3.4.0/ai_image_prompt_factory-3.4.0-py3-none-any.whl
```

### Optional engine skill installer

If the AIPF engine is already installed, its CLI can also copy packaged skill sources:

```bash
aipf skills install --dry-run
aipf skills install
aipf skills status
```

These commands use the current project by default. If the intended project is elsewhere, pass `--project-root`. Ordinary creative use does not require this installer.

This copies skills into that project's `.agents/skills/`. On a wheel-only machine, the installer reads packaged skill sources. `--source-root` can point at a checkout when needed.

Details: [AGENT_SKILL_INSTALLATION.md](AGENT_SKILL_INSTALLATION.md).

## D. Invoke the skill where supported

Open a **fresh** agent chat in the project where the skill was installed.

Prefer explicit named invocation:

- `/ai-image-prompt-factory` — general creative authoring
- `/aipf-fairytale-noir` — Fairytale Noir specialist skill

If your host lists installed skills, confirm `ai-image-prompt-factory` is present. Automatic discovery from a natural request alone is **not verified**. If the skill does not appear, select or name it explicitly.

Distinguish these stages:

| Stage | What it means |
|---|---|
| Source available | The skill files exist in the repository or package |
| Installation success | Files were copied into the project's skill directory |
| Explicit skill invocation | You named or selected `/ai-image-prompt-factory` |
| Automatic host discovery | The host chose the skill without being asked — **not verified** |

## E. Start with a simple creative request

After the skill is active, write a normal request. For example:

```text
A quiet cafe corner with one ceramic cup and morning sidelight.
No historical costume, no noir styling.
```

You do not need to run a classifier or compiler for an ordinary request.

## F. What you should receive

Expect a **provider-ready image-generation prompt**: a readable visual brief you can copy.

Ordinary direct authoring usually produces a skill-authored prompt. That is the normal first result. A compiled receipt (`AIPF_COMPILED_PROMPT`) appears only after a successful structured compile, which is optional.

AIPF does not claim that every prompt is universally better than a prompt you could write yourself, or that the resulting image will be better.

## G. Use the prompt in an image tool

1. Copy the prompt text.
2. Paste it into a separately available image-generation tool that accepts text prompts.
3. Generate there, using that tool's own settings.

AIPF does not guarantee compatibility with every image provider. Image generation is not included in every skill invocation.

Approved prompts in the [public gallery](https://paladinknightmaster.github.io/ai-image-prompt-factory/) may be copied and adapted for image creation to the extent the owner can grant. Gallery artworks themselves are display-only. See [PUBLIC_CREATIVE_ASSET_LICENSING.md](PUBLIC_CREATIVE_ASSET_LICENSING.md).

## H. Ask for more specialist or structured authoring

You can stay on ordinary authoring and simply ask for more direction, for example:

- "Make this a Southern Song-informed ink landscape on silk, not a photograph."
- "Keep the pose readable from a three-quarter camera, and let the satin respond to the turn."
- "Use historically informed Ming embroidery technique rather than a fabric photo filter."

Ask for structured authoring only when you want a reusable recipe, native pack composition, validation, or a compile receipt:

```text
Turn this into a PromptRecipe and compile it if the engine is available.
```

Structured tools remain documented in [PROMPT_RECIPE.md](PROMPT_RECIPE.md) and [CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md). Discovery matching is casefold token/substring ranking, not semantic search.

## Demonstration examples

These are **authored demonstrations** of the kind of prompt AIPF is meant to help write. They are not independently tested live-agent outputs, and no images were generated for them. Optional artistic interpretation is labeled. Mandatory constraints from the user request are preserved.

### 1. Simple idea, with restraint

**Original user request**

```text
A quiet cafe corner with one ceramic cup and morning sidelight.
No historical costume, no noir styling.
```

**AIPF-assisted example prompt**

```text
A quiet contemporary cafe corner. One ceramic cup sits on a small wooden table beside a window. Soft morning sidelight from that window falls across the cup and a short stretch of tabletop. The corner is still and unoccupied. No historical costume and no noir styling. Show the cup's glazed ceramic surface, a faint window reflection in the glaze, and a simple cafe interior beyond, slightly softer than the cup. Natural color, ordinary daylight warmth, photographic but unforced.
```

**Useful contribution**

The request already contains the picture. AIPF's job is mostly restraint: keep one cup, one light, and the user's exclusions, then fill only the missing visual decisions (surface, framing, what stays out of frame). Adding noir, costume, or extra props would violate the brief.

### 2. Research-backed specialist direction

**Original user request**

```text
A small boat on a misty river, like an old Chinese ink painting.
```

**AIPF-assisted example prompt**

```text
An original Southern Song monochrome ink landscape, presented as the painted silk surface itself rather than a photograph of a scroll. Compose a vertical hanging-scroll field: distant hills dissolved in pale wet washes, a broad middle river of reserved unpainted silk, and a nearer bank with slightly darker dry-brush rocks. Place one small boat on the water as a quiet narrative accent, subordinate to the landscape and the empty silk. Let brush-tip taper, wet-wash feathering, and dry-brush drag describe form. Do not simulate photographic depth of field, softbox lighting, airbrush gradients, or a black watercolor overlay on a photo. Do not invent seals, signatures, calligraphy, or fake aging. This is an original historically informed painting, not a reconstruction of a named museum work.
```

**Useful contribution**

"Old Chinese ink painting" is not yet a visual method. AIPF can supply specialist direction already supported by Song and Chinese ink-painting knowledge: reserved silk as active space, Southern Song-informed lyrical mist rather than monumental mountain fill, and ink behavior instead of photographic filters. The Southern Song hanging-scroll treatment is **optional artistic interpretation**; a user who wants a different period, format, or a living photographic scene should say so, and that instruction outranks the default.

### 3. Pose, garment, and photographic relationship

**Original user request**

```text
A fashion photograph of an adult woman in a dark silk evening gown, looking back over her shoulder.
```

**AIPF-assisted example prompt**

```text
A contemporary fashion editorial photograph of one adult woman in a dark silk evening gown, shown from a three-quarter rear angle in a quiet interior. She is mid-turn: weight settled on the supporting foot, torso rotating enough for the requested look-back to be readable, head turning back over the shoulder without an impossible neck twist. Gaze returns toward the camera as an attention event, not as a required smile or story. The near hand rests lightly on the gown at the hip; the far arm stays quiet. Dark silk shows a restrained directional sheen along the folds created by the turn; do not flatten the cloth into plastic shine. Soft directional key light from the camera-left side reveals the face plane and the gown's construction, with the background kept simpler than the figure. Eye-level medium-full framing, enough length to read the gown and the turn. No extra people and no historical costume.
```

**Useful contribution**

The look-back is the load-bearing action. AIPF can coordinate pose, garment response, and camera so the turn, silk, and framing describe one figure rather than a list of unrelated fashion adjectives. The three-quarter rear camera and hip-hand placement are **optional interpretation**. The adult subject, dark silk evening gown, and look-back remain the user's mandatory request. This demonstration does not claim improved anatomy or hand generation.

## Existing public gallery examples

The public site currently shows nine owner-authorized artworks. Their images are gallery display only. Their approved prompts are already public and may be copied or adapted for image creation to the extent the owner can grant.

These notes explain what a user can learn from the existing cards. They do not add new gallery admissions, and they do not claim visual effectiveness.

| Artwork | Artistic intention | Creative mechanism | What to learn |
|---|---|---|---|
| [The Ferry Across Unpainted Water](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | A quiet Southern Song-informed river crossing in which landscape and reserved silk carry the picture | Chinese ink on silk; hanging-scroll hierarchy; travelers kept tiny | Empty silk can be the river. Medium behavior matters more than "ink style" adjectives. |
| [Needlelight Vigil](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | A solitary attendant held in newly completed Ming-informed silk embroidery | Stitch direction, silk sheen, sparse couched metallic thread | The image should read as textile construction, not a photograph with a fabric filter. |
| [Threshold Lantern](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Enchantment under uncertainty at one lantern-lit garden threshold | One combined light-and-architecture focal region; moonlight plus one warm practical | Name the light sources and keep the destination unresolved instead of adding extra spectacle. |
| [The Unspoken Reflection](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Beauty as concealment in a contemporary couture portrait | Satin, velvet, and organza kept materially distinct; mirror reflection subordinate | Material differences and a partial reflection can carry mood without a second person. |
| [Stele of Quiet Offering](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Devotion preserved in compressed carved stone | Low-to-moderate relief; raking light; stone-primary contemporary interpretation | Objecthood first: the slab is the picture, not a living portrait in a museum room. |
| [The Moth at the Veil](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Fragile luminosity at the boundary of visibility and concealment | Wing membrane kept distinct from silk gauze | Separate two translucent materials instead of blending them into one glow. |
| [Cast Quietude](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Human presence translated into a contemporary cast-bronze bust | Continuous copper-alloy objecthood, bust termination, mount | A sculpture prompt should describe metal objecthood, not living skin with a bronze tint. |
| [The Illuminated Silence](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Narrative presence held inside a Gothic illuminated folio | Pigment, gold, and book-page objecthood | The page is the artwork. Do not turn it into a cinematic scene photographed from a manuscript. |
| [The Unpinned Hour](https://paladinknightmaster.github.io/ai-image-prompt-factory/#creative) | Keep a recognizable adult face while changing the hairstyle into a new readable silhouette | Identity-only reference photo plus an exact tested hairstyle-edit prompt | The example used a synthetic adult portrait with long loose source hair. Facial identity stayed recognizable but imperfect. Use an external image editor that accepts a photo reference. Hairstyle variations other than the tested shoulder-length waves remain untested. |

Fairytale Noir labels on some cards are exploratory author-descriptive emphasis unless a native StylePack is explicitly selected. Historical production capabilities on a card describe how that artwork was made; they are not a requirement that every new request use the same packs.

## What AIPF does not claim

- Guaranteed improved image quality
- Improved anatomy or hand generation
- Measured token savings or fewer generation attempts
- Automatic host skill discovery
- Universal image-provider compatibility
- Image generation included in every skill invocation

Retain `HOST_DISCOVERY_NOT_VERIFIED` and `GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED`.

## Update or remove the installed skill

If the skill was installed with the standard Skills CLI:

```bash
npx skills check
npx skills update ai-image-prompt-factory
npx skills remove ai-image-prompt-factory
```

If the skill was installed with the optional AIPF engine installer:

```bash
aipf skills install --force
aipf skills uninstall
```

`aipf skills uninstall` removes installer-managed directories only.

## Where to go next

- Skill installation details: [AGENT_SKILL_INSTALLATION.md](AGENT_SKILL_INSTALLATION.md)
- Capability discovery: [CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md)
- General skill entry point: [`skills/ai-image-prompt-factory/SKILL.md`](../skills/ai-image-prompt-factory/SKILL.md)
- Structured recipes: [PROMPT_RECIPE.md](PROMPT_RECIPE.md)
- Public gallery policy: [PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md](PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md)
- In-checkout runtime contract: [`SKILL.md`](../SKILL.md)
