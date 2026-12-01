# Maa-er Pashe Arekta Chair — production intake

Audio-first original 2D Remotion production at 1920×1080, 24 fps. This repository is at **intake stage**; it is not a completed video, and no designs, timing map, motion preview or final render are approved yet.

- `inputs/`: original narration, script and user-supplied creative specifications.
- `production/intake.md`: verified audio metadata, continuity notes and production status.
- `production/shot_inventory.json`: inventory of all storyboard panels, not an audio timing map.
- `production/storyboard_panels.json`: 84 ordered panel bodies preserved from the source; timestamps deliberately empty. Regenerate with `python scripts/extract_storyboard.py`.
- `research/preliminary_sources.md`: incomplete starting-point source log.

Actual shot timing must be measured from the narration. All visual designs and scenes require the approval gates specified by the included skill. Final artwork is original and code-authored. Full production and a render workflow will be added only after the required approvals.

## Remote audio analysis draft
`Bengali audio analysis draft` is a manually dispatched GitHub Actions CPU job. It generates an **unverified** Bengali automatic transcript with word timestamps; it is not forced alignment, and no timing should be locked without listening and checking against the supplied script. The job downloads a public speech model and Python dependencies on the runner. Results are a temporary workflow artifact; if retained for production they must be backed up and verified separately.

A conservative helper, `scripts/propose_alignment.py`, can suggest unreviewed script-to-ASR matches after the remote transcript exists. It leaves weak matches empty and must not be used to lock shot timing without audio review; it is not phoneme alignment.

When a remote transcription job completes successfully, the `Draft script and ASR candidate mapping` workflow attempts to download its draft artifact and produce provisional matches automatically. If the transcription failed or this job has not completed, there are no candidate results. Its output remains an unreviewed temporary artifact.

### Quality warning
The first complete ASR returned mostly Latin transliteration and corrupt mixed-script text, and **0 of 236** script sentences matched the cautious matcher. Treat those files as diagnostic failures, not sync data. `Compare Bengali ASR models` probes medium and large-v3-turbo on the first 90 seconds remotely before any replacement full run. No automatic system output is considered verified without audio review.

`approvals/character_designs/early_mitu_amena.svg` is an initial, unapproved original vector exploration of two front views, not a completed approval pack. Character turnarounds, expressions, remaining characters and environments have not been finished or approved.

`approvals/environment_designs/village_house_early.svg` is a preliminary wide environment study. It is neither a completed location pack nor an approved background; additional documentary photo research, locations, staging and material refinements are required.

A 90-second remote probe found `large-v3-turbo` produced Bengali script more consistently than `medium`, but with substantial recognition errors. See `production/audio_probe_review.md`; the model is not a substitute for human audio/sync review.

On a successful transcription run, the candidate-mapping workflow also attempts to commit unreviewed diagnostic files under `audio-analysis/large-v3-turbo/` on `main` using the scoped Actions token. A push may be blocked by repository settings or concurrent changes; verify the remote commit before assuming the backup succeeded. These files are not picture-lock timings.

## Remotion technical scaffold

`src/` currently contains only a plainly labelled `SetupOnly` diagnostic composition at 1920×1080, 24 fps, and 22,748 frames (the ceiling of the source audio duration). It contains no story animation or audio and is not a preview or final film. Frame timing, script sync, artwork approval, animation and rendering are unfinished. The GitHub Actions setup workflow installs pinned direct dependencies, typechecks and attempts remote composition discovery. Remote setup validation run 46772028767 passed typechecking and diagnostic-composition discovery. The generated npm lockfile was retrieved; verify its next push and the subsequent `npm ci` run before treating the dependency backup as complete.
