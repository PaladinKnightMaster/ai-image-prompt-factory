# H1 owner publication authorization

**Status:** `OWNER_PUBLIC_AUTHORIZED` for H1 only  
**Recorded:** 2026-12-22  
**Card:** H1 — The Unpinned Hour (`ogc-h1-unpinned-hour`)

This record documents the owner's explicit publication decision. It is not legal
advice and does not claim exclusive copyright.

## Recorded owner decision

I APPROVE public release of exactly one original AIPF creative gallery card:

H1 — The Unpinned Hour

I authorize public display of its verified generated example image, publication
of its exact tested prompt for visitor copying and adaptation, and the minimal
production integration and deployment necessary to release this card.

The approval applies only to H1 and its approved public metadata.

H2 Tidebone Gown and H3 Same Door, Two Weathers remain private.

This approval does not authorize new generated images, paid API requests,
unrelated features, new packs or additional gallery cards.

## Bound identities

| Item | Value |
|---|---|
| Image SHA-256 | `1097689eeab8447d6ced549b82e611720eaa04ebce65fd73a1a248ba0e4ebe89` |
| Exact tested prompt SHA-256 | `3662bbc1e3087464ded803a84a159495d19de6d6fd54507fd70a6b53ccc98f55` |
| Public image path | `website/assets/creative/ogc-h1-unpinned-hour.png` |
| Publication status | `OWNER_PUBLIC_AUTHORIZED` |

## Established publication mechanism

Default public builds read `website/data/creative_cards.public.json` and emit
only cards whose `publication_authorization_status` is
`OWNER_PUBLIC_AUTHORIZED`. H1 is admitted by that fail-closed mechanism. H2 and
H3 are not present in the public source.

## Rights qualification

Public gallery images remain display-only. Approved prompts may be copied,
adapted, and reused for image creation only to the extent the owner can grant
those permissions. This record does not expand that qualified grant into
unconditional exclusivity, a blanket artwork reuse license, or a warranty of
third-party clearance. See
[PUBLIC_CREATIVE_ASSET_LICENSING.md](PUBLIC_CREATIVE_ASSET_LICENSING.md).

Visitor-facing limitations remain part of the approved public metadata: the
tested prompt assumes long loose source hair; facial identity preservation in
the example is recognizable but imperfect; an external image editor that
accepts a photo reference is required; untested hairstyle variations are
identified as untested.
