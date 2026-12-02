# Environment design review V1 — approval gate

## Status

**Pending user review. Do not render/continue the film from these unapproved environments.** This pass creates still designs, not a video or an audio-timed animatic. Existing historical film clips are unchanged.

27 review stages/variants across 15 set families cover all 84 storyboard panel IDs. This is a reusable master-stage coverage plan, not a promise that all final reverse/OTS/insert shot plates are already built.

## Character source and repository boundary

The current film repository uses the independent public library as a Git submodule at `vendor/reference-assets`, pinned to `v1.0.0-baseline` / commit `55c97f82fd83e3b0c06d363da41139a610aa74c9`. Source: https://github.com/gdboy8777-source/assets-library-and-reference-style . No old film character sprites or rejected designs are used. Draft story-specific environments remain in this production repository pending review; do not label them approved or silently add the whole film package to the independent library.

## Deliverables

- `approvals/environment_review_v1/Environment_Approval_Gallery.html`: self-contained interactive gallery. Next/previous, stage selection and Characters ON/OFF. Character-off plates keep actual in-world portrait photos but remove scale-reference people, including sleeping Piu.
- `Environment_Design_Review_V1.pdf`: 27-page review PDF, one stage per page, with character fixtures, storyboard panel IDs and notes outside the art.
- `Environment_Contact_Sheet.jpg`: all stages together.
- `svg/`: 27 editable SVGs with cast fixtures.
- `backgrounds/`: 27 empty-stage SVGs, with scene objects but no scale-reference cast.
- `environment_manifest.json`, `shot_environment_map.json`, `review_scope.json`, `verification.json`.

Art uses flat solid fills and controlled uniform outlines. No textures, gradients, raster images or external font dependencies inside stage SVGs. Bengali shop signs are shaped and outlined as vector paths. All ten character designs appear somewhere in the pack; cast are scale/style references, not final dramatic blocking.

## Continuity decisions and fixes during self-review

1. Character fixtures inherit the actual locked dark outline. An initial missing parent-stroke wrapper was corrected before delivery.
2. Kitchen sink/faucet, water filter and drying rack were added so the opening can be staged in a domestic kitchen, not an empty display room.
3. Cup insert E02 suppresses the distant hero cup; no second P01 appears on the shelf in the same insert.
4. Veranda E04 is pre-wedding: no new blue P05. E27/E23 add it post-wedding only. Ordinary active service cups are ivory, not copies of P05.
5. Final E24 removes P05 from the shelf while it is on the tea table. P01 stays on the shelf.
6. Table/cast tangencies in E04/E24 were reduced by moving the table/fixtures.
7. S48 has its own small Anwar photograph in Mitu's living-room layout (E18), as permitted by the storyboard. Amena's wall photograph is not moved there.
8. Storm exterior E13 and calm final evening exterior E25 are separate states of the same house, not a storm reused for S82.
9. S22 is mapped to a sheltered blackout-veranda variant E14, not an invented bedroom. S23 has Mitu's separate sleeping-area stage E26, with Piu's face unobstructed by the quilt.
10. Post-wedding veranda adds a practical village kitchen glimpse through the same right-hand doorway. The kitchen is not a western restaurant set.

## What is not locked

- Stage design and visual fit await the user's approval. No camera blocking, sitting, hug, hand-to-prop grip, cloth or animation quality is certified by these stills.
- Reference colours are retained on cast even in night plates to enable character/style comparison; final shot-specific lighting is not approved.
- Mitu's bridal costume has not been designed; E08 deliberately uses her baseline outfit for environment scale review.
- The source-script cracked-cup location mismatch (opening Mitu kitchen vs later Amena shelf) remains unresolved. No unsupported transfer scene was invented.
- After stage approval, derive reverse/OTS/close plates and exact narration-aligned blocking; do not assume 84 IDs mean 84 fixed cuts.

## Rebuild

```bash
git submodule update --init --recursive
python -m pip install -r requirements-environments.txt
python scripts/build_environment_review_v1.py
python scripts/verify_environment_review_v1.py
```

Current validation: 54 SVG XML/reference/flat-vector/render checks passed; all 84 panel IDs mapped; all ten character IDs used; matching house/veranda/living day-night geometry; four hero-cup state assertions. Browser gallery stage selection and character toggle were exercised and visually inspected. Structural tests are not a substitute for user/artistic approval.
