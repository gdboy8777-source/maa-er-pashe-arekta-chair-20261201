"""Make a small, unreviewed listening pack from coarse lexical evidence windows.

These are review leads, NOT measured sentence boundaries. Run remotely via GitHub.
"""
import argparse,json,math,wave
from pathlib import Path

def select(rows,ids,padding=1.0):
    if not math.isfinite(padding) or padding<0: raise ValueError('padding must be finite and nonnegative')
    by_id={r['sentenceId']:r for r in rows}
    if len(set(ids))!=len(ids):raise ValueError('duplicate sentence IDs')
    out=[]
    for sentence_id in ids:
        if sentence_id not in by_id:raise ValueError('unknown sentence ID '+sentence_id)
        row=by_id[sentence_id];evidence=row.get('windowEvidence',[])
        if not evidence:raise ValueError('no evidence for '+sentence_id)
        w=evidence[0]
        a,b=w['windowStartSec'],w['windowEndSec']
        if not all(isinstance(v,(int,float)) and math.isfinite(v) for v in (a,b)) or not (0<=a<b):raise ValueError('invalid evidence window')
        out.append({'sentenceId':sentence_id,'script':row['script'],'candidateWindowStartSec':a,'candidateWindowEndSec':b,
                    'clipStartSec':max(0,a-padding),'clipEndRequestedSec':b+padding,'lexicalScore':w['lexicalScore'],
                    'warning':'Coarse lexical candidate only. Audio may omit the target, cut speech, or contain extra speech.'})
    return out

def write_clips(wav,selected,out):
    out.mkdir(parents=True,exist_ok=True)
    with wave.open(str(wav),'rb') as source:
        params=source.getparams();sr=params.framerate;total=params.nframes
        if params.comptype!='NONE':raise ValueError('PCM WAV required')
        for item in selected:
            start=min(total,math.floor(item['clipStartSec']*sr));end=min(total,math.ceil(item['clipEndRequestedSec']*sr))
            if end<=start:raise ValueError('clip outside audio')
            source.setpos(start);data=source.readframes(end-start)
            filename=item['sentenceId']+'.wav'
            with wave.open(str(out/filename),'wb') as dest:
                dest.setnchannels(params.nchannels);dest.setsampwidth(params.sampwidth);dest.setframerate(sr);dest.writeframes(data)
            item.update({'file':filename,'actualClipStartSec':start/sr,'actualClipEndSec':end/sr})
    (out/'review-manifest.json').write_text(json.dumps({'status':'UNREVIEWED CANDIDATES: not sentence timestamps',
            'source':'inputs/narration.wav', 'items':selected},ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--ids',required=True,help='Comma-separated sentence IDs, e.g. T001,T010');ap.add_argument('--output',type=Path,default=Path('audio-review-clips'));ap.add_argument('--padding',type=float,default=1);args=ap.parse_args()
    ids=[s.strip() for s in args.ids.split(',') if s.strip()]
    if not ids or len(ids)>12:ap.error('supply 1 to 12 sentence IDs')
    if not all(len(x)==4 and x[0]=='T' and x[1:].isdigit() for x in ids):ap.error('IDs must have format T001')
    data=json.loads(Path('audio-analysis/finetuned-window-evidence.json').read_text(encoding='utf8'))
    write_clips(Path('inputs/narration.wav'),select(data['rows'],ids,args.padding),args.output)
    print('Listening pack ready; candidate windows are NOT verified alignments.')
if __name__=='__main__':main()
