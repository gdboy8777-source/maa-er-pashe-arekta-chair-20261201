"""Remote ASR model probe. Prints metrics and writes excerpts; not a timing authority."""
import json, os, sys, unicodedata, wave
from pathlib import Path
from faster_whisper import WhisperModel
name=sys.argv[1]
with wave.open('inputs/narration.wav','rb') as src, wave.open('/tmp/narration-probe.wav','wb') as dst:
    dst.setparams(src.getparams())
    dst.writeframes(src.readframes(90*src.getframerate()))
model=WhisperModel(name,device='cpu',compute_type='int8',cpu_threads=4)
segments,info=model.transcribe('/tmp/narration-probe.wav',language='bn',beam_size=5,word_timestamps=True,vad_filter=True)
rows=[{'start':s.start,'end':s.end,'text':s.text} for s in segments]
text=' '.join(x['text'] for x in rows)
letters=[c for c in text if c.isalpha()]
bangla=sum(1 for c in letters if 'BENGALI' in unicodedata.name(c,''))
result={'model':name,'start_seconds':0,'duration_seconds':90,'bangla_letter_fraction':bangla/len(letters) if letters else 0,'script_warning':'Language/script ratio alone is not an accuracy or synchronization test. Inspect against actual audio and supplied script.','segments':rows}
p=Path('asr-probe');p.mkdir(exist_ok=True); (p/('probe-'+name+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Model:',name,'Segments:',len(rows),'Bengali character fraction:',round(result['bangla_letter_fraction'],3))
