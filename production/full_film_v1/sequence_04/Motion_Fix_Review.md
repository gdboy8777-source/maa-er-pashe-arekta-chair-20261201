# Sequence 04 remote QC failure and correction

Original GitHub run 46948380971: sequences 01–03 succeeded. Sequence 04 rendered all 3303 frames, but its motion gate failed: 2409/3303 changing frames = 72.93%, below the unchanged 80% minimum. Independent analysis of the downloaded MP4 confirmed full video/audio decode, no black frames, and original-source audio correlation above 0.98; this does not cancel the failed motion gate.

Per-shot analysis identified especially static listening/hand-hold scenes and the cracked-cup insert. Correction: independent small breathing/shoulder movement with the elbow/wrist controls counter-transformed to retain world-space contacts, a staggered empathetic nod during the final shared-fear beat, and a restrained camera push into the cracked-cup memory insert. Planted feet and hero-object chronology are unchanged. The global 80% motion rule was NOT relaxed.

A targeted test rendered 192 frames at 1080p/24fps through the same H.264 CRF18 codec. All four formerly weak sampled spans passed the unchanged per-pair motion measurement, with 91.49–100% moving pairs. This targeted test is not a complete re-render or proof that the full corrected sequence passes. A fresh GitHub Actions job is required.

The verifier now writes its complete measured receipt before failing the motion assertion, so future failed artifacts include machine-readable diagnostics. Its thresholds are unchanged.
