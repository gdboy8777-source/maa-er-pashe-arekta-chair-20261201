"""Transcribe overlapping WAV regions remotely as separate, unverified diagnostics.
Never treat overlap as an edited timeline or a forced alignment.
"""
import json
import os
import tempfile
import wave
from pathlib import Path
from faster_whisper import WhisperModel

INDEX = int(os.environ['CHUNK_INDEX'])
LENGTH = 120
OVERLAP = 12
if INDEX < 0:
    raise ValueError('negative chunk index')
with wave.open('inputs/narration.wav', 'rb') as src:
    rate = src.getframerate()
    total_frames = src.getnframes()
    total = total_frames / rate
    nominal_start = INDEX * LENGTH
    if nominal_start >= total:
        raise ValueError('chunk index outside audio')
    nominal_end = min(total, (INDEX + 1) * LENGTH)
    start_frame = max(0, (nominal_start - OVERLAP) * rate)
    end_frame = min(total_frames, int((nominal_end + OVERLAP) * rate))
    actual_start = start_frame / rate
    actual_end = end_frame / rate
    with tempfile.NamedTemporaryFile(suffix='.wav') as temp:
        with wave.open(temp.name, 'wb') as dst:
            dst.setnchannels(src.getnchannels())
            dst.setsampwidth(src.getsampwidth())
            dst.setframerate(rate)
            src.setpos(start_frame)
            remaining = end_frame - start_frame
            while remaining:
                count = min(rate * 10, remaining)
                dst.writeframes(src.readframes(count))
                remaining -= count
        model = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
        segments, info = model.transcribe(temp.name, language='bn', beam_size=5, word_timestamps=True, vad_filter=True)
        rows = []
        for seg in segments:
            rows.append({'start': round(seg.start + actual_start, 3),
                         'end': round(seg.end + actual_start, 3),
                         'text': seg.text,
                         'words': [{'start': round(w.start + actual_start, 3),
                                    'end': round(w.end + actual_start, 3),
                                    'word': w.word, 'probability': w.probability}
                                   for w in (seg.words or [])]})
result = {'status': 'UNREVIEWED OVERLAPPING AUDIO CHUNK; NOT LOCKED TIMING',
          'model': 'faster-whisper large-v3-turbo int8', 'chunk_index': INDEX,
          'nominal_start': nominal_start, 'nominal_end': nominal_end,
          'audio_start': actual_start, 'audio_end': actual_end,
          'source_duration': total, 'segments': rows}
out = Path('chunk-analysis')
out.mkdir(exist_ok=True)
(out / f'chunk-{INDEX:02}.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Unverified chunk', INDEX, 'seconds', actual_start, actual_end, 'segments', len(rows))
