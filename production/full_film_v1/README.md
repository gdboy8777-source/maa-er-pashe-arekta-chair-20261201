# Full-film production — canonical film repository

Repository: `gdboy8777-source/maa-er-pashe-arekta-chair-20261201`.
This is the film repo, NOT the standalone public character/asset library.

## User authorization

- The original 120-second narration/acting test was praised and full-film production authorized.
- The user then approved the 32-second speaker-mouth/Bengali-bubble/atmosphere proof and asked to continue without another small-proof approval gate.
- Retain the V4 cast, supplied single-narrator audio, speaker-only dialogue mouths, character-anchored face-safe bubbles, physical acting and restrained environmental life.
- No script, storyboard or film narration is to be copied into the standalone library repo.

## What is actually implemented

- `scripts/build_film_sequence_01.py`: reapplies the approved shared dialogue/bubble/FX runtime to the praised 0–120s acting pass. All 16 shot midpoints and 21 targeted dialogue/contact samples rendered with speaker/face/pointer assertions passing. Source implementation exists; the updated complete 120s pass has not yet been rendered.
- `scripts/film_dialogue_runtime.py`: shared mouth-pose candidates, role-dialogue gating, irregular blinks extended over the whole film, actor-specific emotions, seated/floor-seated variants and Bengali shaping. Bubble layout checks both its body and pointer against visible faces, including separately registered portrait faces.
- `scripts/build_film_sequence_02.py`: 17 shots covering original narration 120–252 seconds: pocket/chocolate reveal, child bounce/landing, father's promise, hospital arrival/embrace, bag-to-hand glasses extraction, shop closure, family montage and storm phone call.
- `scripts/build_film_sequence_03.py`: 20 shots covering 252–430.458333 seconds: greens sorting, tea handover, mother/daughter conflict, floor/chair staging, cup catch, Mahbub discussion, Rakib call and Mitu's self-recognition.
- `scripts/build_film_sequence_04.py`: 15 shots covering 430.458333–568.083333 seconds: Karim explains companionship without replacing Anwar; Shiuli and Mitu share fear around the old sewing machine and cracked cup. Eighty sampled preflight frames passed; render not yet started.
- `full_dialogue_direction_v1.json`: 52 authored dialogue acting arcs and 120 exact-script bubble pages. An authored direction is not a rendered animation.
- The first 120-second updated pass and sequence 04 still need rendering. Later scenes after 568.083333 seconds are NOT yet implemented. Sequence 04 is implemented and preflighted but not rendered.

## Reproducible local or remote sequence run

```sh
git submodule update --init --recursive
python -m pip install -r requirements-film.txt
python scripts/build_film_sequence_02.py          # internal stills/preflight images
python scripts/build_film_sequence_02.py --render
python scripts/verify_film_sequence.py 02
python scripts/build_film_sequence_03.py --render
python scripts/verify_film_sequence.py 03
python scripts/build_film_sequence_04.py --render
python scripts/verify_film_sequence.py 04
```

Python 3.13; Cairo runtime required. Font and V4 rig come from the pinned `vendor/reference-assets` submodule. No downloaded reference photography is needed to render. Backgrounds are the original SVG files in `approvals/environment_redesign_v3/backgrounds/`.

GitHub Actions workflow: `.github/workflows/film-production-sequences.yml` renders and technically checks the implemented sequences in separate runner jobs. It is prepared source, not proof that a remote workflow was dispatched. Artifact names include the source SHA. Artifacts have 30-day retention; final deliverables must additionally be backed up durably (for example a GitHub Release), not left only in artifacts.

## Remotion final assembly

`src/film.tsx` defines the actual `MaaErPasheArektaChair` composition with seven explicit, gap-free frame intervals at 1920×1080/24fps/22748 frames. It assembles code-generated SVG animation passes; it is not yet a direct per-frame React port of the Python character rig. The clip renderers use SVG + Cairo + FFmpeg. This distinction must not be hidden.

The final composition mutes segment audio and uses the single continuous original narration, avoiding chunk AAC padding and discontinuities. `scripts/prepare_remotion_assembly.py` **refuses** to stage a full-film render if any segment, source hash, frame count, timing review or artistic QC receipt is missing. It must not manufacture placeholder scenes or call a diagnostic slate the film.

```sh
npm ci
npm run typecheck
python scripts/prepare_remotion_assembly.py
# Only after the preceding full-film preflight succeeds, on a remote runner:
npx remotion render src/index.ts MaaErPasheArektaChair final-film.mp4 --codec=h264
```

## Timing evidence: not an acoustic certification

V1 compared script/ASR characters and sometimes generated implausible short medians. V2 performs global monotonic fuzzy-word matching with 1:2/2:1 token support, preserves ASR word boundaries, and retains the underlying evidence. Some early utterance starts include untrimmed pauses, ASR streams disagree, and lexical output has spelling errors.

**No dialogue is independently listening-verified or phoneme-alignment-certified.** This is an unresolved full-delivery QC issue, not a reason to relabel ASR hypotheses as ground truth. `dialogue_word_evidence_v2.json` is a proposed internal timing source only. Its 42 broader lexical/boundary flags are not directly comparable with the narrower V1 26-flag count.

## Known continuity/research limitations

- The cracked memory cup opens in Mitu's kitchen but later appears on Amena's shelf in the supplied story. No unseen transfer is invented. The simultaneous duplicate was removed from the phone-call stages.
- New blue cup is distinct from the cracked cream cup; steam belongs only to newly served tea.
- V3 environment research quota and complete full-film continuity checks remain unfinished. Existing technical SVG checks do not certify those artistic criteria.
- Local sequence renders were started before restoring remote write access. Do not claim these jobs ran on GitHub Actions.

## Git hygiene

Commit code, vector source, timing evidence, decisions and QC receipts. Do not commit generated frame caches, dependency trees, partial MP4s, third-party reference-photo collections or credentials. A local commit is NOT a confirmed GitHub backup; verify the remote SHA after a successful authenticated push.

## Interrupted local sequence 02 recovery

The first local process exited with status 137 near the end. Its finalized silent prefix was decodable: 3079 frames. `scripts/recover_interrupted_sequence.py 02` preserved those frames, rendered only the missing 89 frames, joined losslessly and muxed the original 120–252s narration. Full technical decode passed all 3168 frames; source-audio correlation was 0.9999479904. See `sequence_02/recovery.json` and `sequence_02/verification.json`. The original prefix runtime snapshot was not captured, so this remains an internal pass, not a certified canonical-release render. Final artistic/timing review is still required.

## Sequence 03 render result

The local sequence 03 job finished successfully: 4283 frames / 178.458333 seconds / 1920×1080 at 24fps. Full audio/video decode, zero-black-frame, motion and original-source audio-correlation checks passed; correlation 0.9998918616. Receipt: `sequence_03/verification.json`. Technical success is not independent dialogue listening or final artistic approval. Future render jobs now record source-file hashes, film commit and pinned library commit in their runtime receipt.

## Authenticated GitHub production resumed

User-supplied temporary authentication succeeded. The source commits through `e007ca8384ae7fb453f04d2f10c9b7b77022b8b8` were pushed and independently checked against the remote `main` ref. The repository is public. GitHub Actions run [46948380971](https://github.com/gdboy8777-source/maa-er-pashe-arekta-chair-20261201/actions/runs/46948380971) has four separate production jobs for sequences 01, 02, 03 and 04. All four completed dependency setup and reached the actual SVG animation rendering step when checked. This supersedes the earlier authentication blocker, but is NOT a claim that the jobs finished, that all seven film parts exist, or that the full film passed final QA. No credential is included in source, receipts or workflow files.

## Remote run result and sequence 04 correction

Run 46948380971 finished: sequences 01, 02 and 03 passed render plus technical QC; sequence 04 finished rendering but failed the unchanged motion gate (2409/3303 changing frames, 72.93% vs required 80%). The passed remote artifacts have been downloaded and their video SHA256 hashes checked against the runner receipts. The sequence 04 artifact was inspected and its weak-motion shots measured individually; see `sequence_04/Motion_Fix_Review.md`. The motion correction passed targeted encoded tests, but a new full sequence-04 render/QC is still needed. Do not label the original red workflow as successful.

## Remaining sequences implemented and remote rendering launched

Sequences 05–07 now contain 50 directed shots covering the missed wedding through the final second chair. Local preflight visited 581 samples and 215 dialogue layouts, including shot joins, silent acting and all dialogue/page transitions. These are preflight checks, not full movie/listening certification. Sources and workflow were pushed and independently verified at `45537e4086ffd7ffd1c7a60c7a76f263ccad1347`. Actual remote render run: https://github.com/gdboy8777-source/maa-er-pashe-arekta-chair-20261201/actions/runs/46961657250 .

Successful fixed sequence 04 has been downloaded, its SHA256 matched to the runner receipt: motion fraction 0.9975779594 and original-audio correlation 0.9999350415.

The `Assemble full-length film review` workflow is designed to run automatically when the rendering workflow succeeds. It verifies all seven real artifacts, discards segment audio, stream-copies the complete animation and muxes the unchanged original narration once. Its output is explicitly a full-length **production review**, not an artistically certified final. The final Remotion gate remains fail-closed pending genuine timing/listening/artistic review; no review flag is fabricated.

## All seven remote segment technical checks passed

Render run 46961657250 completed successfully for sequences 05, 06 and 07. Downloaded MP4 SHA256 hashes match each runner verification receipt. Together with the earlier successful sequences 01–04, all seven segment renders now pass technical QC. This is not a claim of exact dialogue phonemes, listening verification or final artistic certification. Automatic full-length review assembly is run 46964906205; its completion/artifact status must be checked independently.

## Full-length review export completed

Assembly run 46964906205 succeeded and uploaded artifact 15652006161. Downloaded full review MP4: 63,185,493 bytes, 22,748 frames, 1920×1080 at 24fps, 947.833333s. SHA256 `cf23b6366ab5d59228f3a91539766347551a753736b95c82a3804830d07914c6` matches the remote receipt. Full audio/video decode passed, zero black frames, motion fraction 0.9492703, original-source audio correlation 0.9999383. Original narration is used once continuously without voice generation or time stretch.

The full review MP4 has been presented as a downloadable workspace attachment. This is not final artistic or exact timing/phoneme certification: `dialogueTimingReviewed`, `artisticReviewComplete` and `finalDeliveryReady` remain false. See `full_review/REVIEW_NOTES.md` and `full_review/verification.json`.
