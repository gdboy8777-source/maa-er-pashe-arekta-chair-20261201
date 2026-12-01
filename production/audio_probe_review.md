# Remote ASR probe review — 90 seconds

- Successful model comparison run: https://github.com/gdboy8777-source/maa-er-pashe-arekta-chair-20261201/actions/runs/46758307686
- `medium` produced Devanagari-script output and 0 candidate matches among the first 20 script sentences using the conservative Bengali-string matcher. It is not a usable exact Bengali script-alignment source.
- `large-v3-turbo` produced Bengali-script output. Of the first 20 script sentences, the cautious string matcher marked 15 as tentative matches. This is not a transcription-accuracy score and the candidates have not been verified against audio. Several pronunciations and words are recognizably inaccurate.
- Next action: run `large-v3-turbo` for the full original recording on GitHub Actions with word timestamps. Preserve the source audio unchanged. The resulting draft, automated candidates, and inferred word times remain unreviewed until checked against the sound itself.
- Timing and speaker lip-sync remain unlocked. A matched ASR segment can cover more than one script sentence, so naive automatic matching can omit or misassign adjacent sentences; no missing sentence should be silently skipped.
