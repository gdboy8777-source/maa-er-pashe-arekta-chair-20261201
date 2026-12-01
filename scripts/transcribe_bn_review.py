"""Timestamp-free Bengali hypotheses in overlapping short windows, not a timing map."""
import json,os,tempfile,wave
from pathlib import Path
from faster_whisper import WhisperModel
index=int(os.environ['CHUNK_INDEX'])
if index not in range(8): raise ValueError('invalid group')
model=WhisperModel('bytx/tugstugi-medium-bn-ct2',device='cpu',compute_type='int8',cpu_threads=4)
rows=[]
with wave.open('inputs/narration.wav','rb') as src:
    rate=src.getframerate();total_frames=src.getnframes();total=total_frames/rate
    for core_start in range(index*120,min((index+1)*120,int(total)+1),10):
        if core_start>=total:break
        core_end=min(total,core_start+10)
        first=max(0,(core_start-1)*rate);last=min(total_frames,int((core_end+1)*rate))
        start,end=first/rate,last/rate
        with tempfile.NamedTemporaryFile(suffix='.wav') as tmp:
            with wave.open(tmp.name,'wb') as dst:
                dst.setnchannels(src.getnchannels());dst.setsampwidth(src.getsampwidth());dst.setframerate(rate)
                src.setpos(first);dst.writeframes(src.readframes(last-first))
            segments,_=model.transcribe(tmp.name,language='bn',beam_size=5,without_timestamps=True,
                                        vad_filter=False,condition_on_previous_text=False)
            text=' '.join(x.text.strip() for x in segments)
        rows.append({'nominalStart':core_start,'nominalEnd':core_end,'audioWindowStart':start,'audioWindowEnd':end,
                     'text':text,'status':'unreviewed; clip bounds are not word or sentence timestamps'})
        print('Unreviewed window',start,end,'characters',len(text),flush=True)
out=Path('bn-review');out.mkdir(exist_ok=True)
(out/f'group-{index:02}.json').write_text(json.dumps({'status':'UNREVIEWED transcription guesses; not timing alignment',
 'model':'bytx/tugstugi-medium-bn-ct2','group':index,'sourceDuration':total,'windows':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
