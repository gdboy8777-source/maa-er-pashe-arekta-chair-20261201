"""Diagnostic Bengali fine-tuned model: short transcript guesses, not alignment."""
import json,tempfile,wave
from pathlib import Path
from faster_whisper import WhisperModel

intervals=[(0,10),(154,164),(164,174),(838,848)]
model=WhisperModel('bytx/tugstugi-medium-bn-ct2',device='cpu',compute_type='int8',cpu_threads=4)
results=[]
with wave.open('inputs/narration.wav','rb') as src:
    rate=src.getframerate()
    for start,end in intervals:
        with tempfile.NamedTemporaryFile(suffix='.wav') as tmp:
            with wave.open(tmp.name,'wb') as dst:
                dst.setnchannels(src.getnchannels());dst.setsampwidth(src.getsampwidth());dst.setframerate(rate)
                src.setpos(start*rate);dst.writeframes(src.readframes((end-start)*rate))
            segs,_=model.transcribe(tmp.name,language='bn',beam_size=5,without_timestamps=True,
                                    vad_filter=False,condition_on_previous_text=False)
            text=' '.join(x.text.strip() for x in segs)
        results.append({'audioWindowStart':start,'audioWindowEnd':end,'text':text,
                        'status':'unreviewed text only; clip bounds are not word timestamps'})
        print('Diagnostic window',start,end,'characters',len(text),flush=True)
out=Path('probe-bn');out.mkdir(exist_ok=True)
(out/'finetuned-probe.json').write_text(json.dumps({'model':'bytx/tugstugi-medium-bn-ct2',
 'status':'unreviewed transcription-only probe; boundaries can cut words', 'windows':results},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
