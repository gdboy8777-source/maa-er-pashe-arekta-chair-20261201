"""Draft ASR only. Times and words must be checked against the source audio."""
import json, os, wave
from faster_whisper import WhisperModel

os.makedirs('audio-analysis', exist_ok=True)
with wave.open('inputs/narration.wav','rb') as f:
    meta = {'channels':f.getnchannels(),'sample_rate':f.getframerate(),'sample_width_bytes':f.getsampwidth(),'samples':f.getnframes(),'duration_seconds':f.getnframes()/f.getframerate()}
model_name = os.environ.get('ASR_MODEL', 'small')
model = WhisperModel(model_name, device='cpu', compute_type='int8', cpu_threads=4)
segments, info = model.transcribe('inputs/narration.wav', language='bn', beam_size=5, word_timestamps=True, vad_filter=True)
rows=[]
for seg in segments:
    rows.append({'start':seg.start,'end':seg.end,'text':seg.text,'words':[{'start':w.start,'end':w.end,'word':w.word,'probability':w.probability} for w in (seg.words or [])]})
with open('audio-analysis/whisper-draft.json','w',encoding='utf8') as f:
    json.dump({'status':'unverified ASR draft; do not treat as ground truth or forced alignment','model':'faster-whisper '+model_name+' int8','audio':meta,'segments':rows},f,ensure_ascii=False,indent=2)
with open('audio-analysis/transcript-draft.txt','w',encoding='utf8') as f:
    f.write('\n'.join(r['text'].strip() for r in rows))
print('Generated unverified Bengali ASR draft; segments:',len(rows))
