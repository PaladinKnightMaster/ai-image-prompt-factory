# Public website (Creative Factory Gallery)

Static site generated for GitHub Pages.

```bash
python website/generate_gallery.py
```

Outputs land in `website/generated/` and are what Pages deploys.

## Sections

1. **Creative Gallery** — nine owner-authorized artworks (eight genuine-launch CR cards plus H1 The Unpinned Hour; no synthetic demo in the launch set), plus the separately authorized six-look Hairstyle Salon collection and the Ming Inspirations three-work collection  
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

The Hairstyle Salon collection in `website/data/hairstyle_salon.candidate.json` follows the same fail-closed rule. Default public builds emit the Salon only when the collection and every look are `OWNER_PUBLIC_AUTHORIZED`. If authorization is absent, generator-owned Salon outputs are removed from the output directory. Public viewing assets are the optimized WebP previews; full-resolution experimental originals are not published.

The Ming Inspirations collection in `website/data/ming_inspirations.candidate.json` follows the same fail-closed rule. Default public builds emit the collection only when the collection and every work are `OWNER_PUBLIC_AUTHORIZED` and the recorded authorization hashes match. If authorization is absent, generator-owned collection outputs are removed from the output directory. Public viewing assets are the optimized WebP previews; full-resolution experimental originals and the private identity fixture are not published.

Private owner preview (external output only):

```bash
python website/generate_gallery.py \
  --creative-cards /path/to/private_cards.json \
  --include-unauthorized \
  --private-mode \
  --out /path/outside/repo/private_preview_rendered
```

The collected APC/FSC/GAC/LAC/LCC source corpus is never copied into this site.
