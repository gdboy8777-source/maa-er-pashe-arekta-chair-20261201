# Backup manifest

Status is limited to what was verified at the time of the last inspection; a local commit is not a remote backup. None of the diagnostic ASR is approved timing.

| Item | Intended storage | Verification / status |
|---|---|---|
| Original narration WAV | Git history | GitHub contents metadata reported 45,495,884 bytes; local SHA-256 a2821ef20e225145960c4e93931233b16fd57b6e89d8982a28a37fab4d74efce; intake CI passed on GitHub |
| Script, storyboard, style bible, skill | Git history | Remote initial commit verified; audio-to-script agreement remains unverified |
| Shot inventory and full storyboard panel extraction | Git history | Backed up and intake CI passed; all timings unlocked |
| Research, early unapproved character and environment studies | Git history | Remote commit 91e17b9 verified, subject to later commits |
| Small-model diagnostics and probes | Git history | Diagnostic only; first full ASR failed quality control. Probe remains unverified |
| Full `large-v3-turbo` draft and candidate matches | Actions artifacts + local Git commit | Runs 46759041779 and 46762286153 succeeded; artifact downloads verified; critically incorrect opening timestamps and missing content; backed up in verified remote commit 0b4bb65, but must not be used for sync |
| Approved artwork, Remotion production, final MP4 | Not yet produced | Not applicable |

| Remotion setup scaffold and npm lockfile | Git history | Scaffold passed remote setup/typecheck/composition discovery in run 46772028767; lockfile retrieved from that run; next push and fresh `npm ci` require verification. No story animation or audio in scaffold. |
