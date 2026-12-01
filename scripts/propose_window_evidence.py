"""Find rough ASR evidence for script sentences; clip windows, NOT sentence timings."""
import difflib,json,sys,unicodedata
from pathlib import Path
from propose_alignment import sentences

def norm(text):
    text=unicodedata.normalize('NFC',text).casefold()
    return ' '.join(''.join(c if unicodedata.category(c)[0] in 'LMN' else ' ' for c in text).split())

def partial_score(sentence, transcript):
    """Compare sentence to local word groups; this is not a confidence probability."""
    a=norm(sentence);words=norm(transcript).split();size=len(a.split())
    if not a or not words:return 0.0
    low=max(1,size-2);high=min(len(words),size+3);best=0.0
    if low>high:
        return difflib.SequenceMatcher(None,a,' '.join(words),autojunk=False).ratio()
    for i in range(len(words)):
        for n in range(low,high+1):
            if i+n>len(words):break
            v=difflib.SequenceMatcher(None,a,' '.join(words[i:i+n]),autojunk=False).ratio()
            if v>best:best=v
            if best>0.995:return best
    return best

def rank(sentence, windows):
    scored=[]
    for w in windows:
        score=partial_score(sentence,w['text'])
        if score>=.55:scored.append((score,w))
    scored.sort(key=lambda x:(-x[0],x[1]['audioWindowStart']))
    # Adjacent windows are not combined: they overlap by design and may conflict.
    return [{'windowStartSec':w['audioWindowStart'],'windowEndSec':w['audioWindowEnd'],
             'lexicalScore':round(score,3),'asrText':w['text']} for score,w in scored[:3]]

def main():
    files=sorted(Path('audio-analysis/finetuned-unreviewed').glob('group-*.json'))
    if len(files)!=8:raise ValueError('all eight unreviewed model groups are required')
    windows=[]
    for path in files:
        data=json.loads(path.read_text(encoding='utf8'))
        if data['status']!='UNREVIEWED transcription guesses; not timing alignment':raise ValueError('unexpected status')
        windows.extend(data['windows'])
    windows.sort(key=lambda x:x['audioWindowStart'])
    rows=[]
    for i,sentence in enumerate(sentences(Path('inputs/script.txt').read_text(encoding='utf-8-sig')),1):
        evidence=rank(sentence,windows)
        rows.append({'sentenceId':f'T{i:03d}','script':sentence,'windowEvidence':evidence,
                     'status':'requires audio listening; clip windows are NOT sentence times',
                     'audioStartSec':None,'audioEndSec':None})
    out=Path('audio-analysis/finetuned-window-evidence.json')
    out.write_text(json.dumps({'status':'UNREVIEWED LEXICAL WINDOW EVIDENCE; NOT ALIGNMENT',
        'limitations':'Full script may not match audio. Candidates may repeat, overlap, omit or have wrong order. Clip bounds are not word or sentence timestamps. Do not use for lip sync.',
        'rows':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Sentences',len(rows),'at least one lexical evidence window',sum(bool(x['windowEvidence']) for x in rows),flush=True)
if __name__=='__main__':main()
