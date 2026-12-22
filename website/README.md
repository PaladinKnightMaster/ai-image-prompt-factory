# Public website (Creative Factory Gallery)

Static site generated for GitHub Pages.

```bash
python website/generate_gallery.py
```

Outputs land in `website/generated/` and are what Pages deploys.

## Sections

1. **Creative Gallery** — nine owner-authorized artworks (eight genuine-launch CR cards plus H1 The Unpinned Hour; no synthetic demo in the launch set)  
2. **Prompt Library** — approved prompts with copy controls  
3. **Capability Explorer** — registry-backed native packs, manual refs, skills  
4. **Research Lab** — preserved scientific / benchmark cases  
5. **Docs / Quick Start** — on-site first-use guidance, GitHub documentation links, and JSON indexes  

Artwork reuse is display-only; software remains MIT. See `docs/PUBLIC_CREATIVE_ASSET_LICENSING.md`.

## Publication boundary (fail-closed)

Default builds read `website/data/creative_cards.public.json` and emit only cards whose:

`publication_authorization_status == OWNER_PUBLIC_AUTHORIZED`

Unauthorized fixtures must not appear in `website/generated`.  
Do not pass `--include-unauthorized` with `--out website/generated` (refused).

Private owner preview (external output only):

```bash
python website/generate_gallery.py \
  --creative-cards /path/to/private_cards.json \
  --include-unauthorized \
  --private-mode \
  --out /path/outside/repo/private_preview_rendered
```

The collected APC/FSC/GAC/LAC/LCC source corpus is never copied into this site.
