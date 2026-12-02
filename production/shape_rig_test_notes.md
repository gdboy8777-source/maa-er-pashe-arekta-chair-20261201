# Shape-rig cast test — corrective rebuild (status, not approval)

File: `approvals/animation_tests/shape_rig_cast_test_120s.mp4`
Source: `scripts/rebuild_shape_profiles.py` · 1920×1080 · 24 fps · 2,880 frames · 120 s · silent
Rendered/verified 2026-12-02: full decode, all 2,880 frames, per-character contact sheets inspected.

Cast gauntlet: 4 × 30 s — Mitu 0–30, Amena 30–60, Anwar 60–90, Karim 90–120.
Each runs the same five scenes: side walk / side talk / back walk / sit & stand / cup pick-up.
Per-character parameters now include leg colour (Amena barefoot with anklets, Anwar grey
trousers, Karim grey trousers). All four keep their distinct geometric head shapes in
side and back view; back arms stay behind/outside the torso; side view shows one arm.

## Defects in the rejected reel this rig removes
- **Back view arms on the back** → back arms are separate limbs placed behind and
  outside the torso silhouette, hanging at the hem line with oval hands. They never
  cross the back of the garment.
- **Side view four hands** → side view renders exactly one visible near arm (far arm
  fully occluded) and one visible near leg; a single far-leg underlay passes behind
  the garment during walk only.
- **Boiling lines** → none. Every outline is static; only joints move.
- **Faces going human-like in profile** → side head keeps each character's geometric
  construction (same shape family as the approved-direction front views; draft sheet
  `character_designs/shape_first_profile_back_draft.png`).
- **Hand/cup contact** → grab happens at tabletop height (y≈352), cup sits on the
  table before, travels with the hand after, returns to the table on release.
- **Sit/stand** → hips settle to seat height with forward shin, stand-up reverses it.

## Scenes in this 30 s test (Mitu only)
1. 0–6 s side walk · 2. 6–12 s side talk (one arm gestures, mouth shapes, blinks)
3. 12–18 s back walk · 4. 18–24 s sit & stand · 5. 24–30 s reach & pick up cup.

## Still open / not claimed fixed
- Other three characters not yet run through this rig in motion.
- Full 2-minute reel not rebuilt yet — this is the rig validation step only.
- Side/back head shapes are a working draft, not user-approved.
