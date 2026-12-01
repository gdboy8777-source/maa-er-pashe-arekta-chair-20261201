"""Independent overlapping short-window ASR, strictly unreviewed diagnostic output."""
import json
import os
import tempfile
import wave
from pathlib import Path
from faster_whisper import WhisperModel

index = int(os.environ['CHUNK_INDEX'])
if index not in range(8):
    raise ValueError('chunk index must be in 0..7')
core = int(os.environ.get('CORE_SECONDS', '20'))
overlap = int(os.environ.get('OVERLAP_SECONDS', '3'))
if core < 1 or 120 % core or not 0 <= overlap <= 10:
    raise ValueError('invalid core/overlap; core must divide 120')
model = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
results = []
with wave.open('inputs/narration.wav', 'rb') as src:
    rate = src.getframerate()
    total_frames = src.getnframes()
    total = total_frames / rate
    for nominal_start in range(index * 120, min((index + 1) * 120, int(total) + 1), core):
        nominal_end = min(total, nominal_start + core)
        if nominal_start >= total:
            break
        start_frame = max(0, (nominal_start - overlap) * rate)
        end_frame = min(total_frames, int((nominal_end + overlap) * rate))
        actual_start, actual_end = start_frame / rate, end_frame / rate
        with tempfile.NamedTemporaryFile(suffix='.wav') as tmp:
            with wave.open(tmp.name, 'wb') as dst:
                dst.setnchannels(src.getnchannels())
                dst.setsampwidth(src.getsampwidth())
                dst.setframerate(rate)
                src.setpos(start_frame)
                dst.writeframes(src.readframes(end_frame - start_frame))
            segments, _ = model.transcribe(tmp.name, language='bn', beam_size=5,
                                           word_timestamps=True, vad_filter=True,
                                           condition_on_previous_text=False)
            rows = []
            for seg in segments:
                rows.append({'start': round(seg.start + actual_start, 3),
                             'end': round(seg.end + actual_start, 3), 'text': seg.text,
                             'words': [{'start': round(w.start + actual_start, 3),
                                        'end': round(w.end + actual_start, 3),
                                        'word': w.word, 'probability': w.probability}
                                       for w in (seg.words or [])]})
        results.append({'nominal_start': nominal_start, 'nominal_end': nominal_end,
                        'audio_start': actual_start, 'audio_end': actual_end,
                        'segments': rows})
        print('Unreviewed region', nominal_start, nominal_end, 'segments', len(rows), flush=True)
out = Path('micro-analysis')
out.mkdir(exist_ok=True)
(out / f'group-{index:02}.json').write_text(json.dumps({
    'status': 'UNREVIEWED overlapping short-window ASR; NOT a locked timing map',
    'model': 'faster-whisper large-v3-turbo int8', 'group': index,
    'source_duration': total, 'core_seconds': core, 'overlap_seconds': overlap, 'regions': results}, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
