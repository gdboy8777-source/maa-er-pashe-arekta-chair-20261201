# Timing-map structural guardrails — no timings supplied

`scripts/validate_timing_map.py` is a preliminary structural validator for a future **human audio-reviewed** shot timing map. It checks 24 fps, contiguous half-open frame ranges from frame 0 to 22748, coverage of every storyboard shot ID, named review attribution, and character-only dialogue lip-sync spans within their shot. A span split across cuts must be represented as cut-local portions. It does not establish the reviewer actually listened, validate the recording, catch all narrative inconsistencies, judge phonemes, or prove artistic/audio sync. Its test data are fabricated examples and never production timing.

Run `python scripts/validate_timing_map.py path/to/reviewed-map.json` from project root. Review status and reviewer are attestations, not verification. The last video frame may extend beyond the WAV by less than one frame because 947.83 s is rounded up at 24 fps.
