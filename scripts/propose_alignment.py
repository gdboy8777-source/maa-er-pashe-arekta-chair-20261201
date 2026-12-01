"""Find unreviewed script/ASR matches. Not forced alignment; never produces locked timing.

Usage: python scripts/propose_alignment.py audio-analysis/whisper-draft.json
Only ASR segments supply proposed times. Weak or ambiguous matches are null.
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize('NFC', s).casefold()
    # Keep Bangla combining marks (a naive \w regex loses vowel signs).
    return ' '.join(''.join(c if unicodedata.category(c)[0] in 'LMN' else ' ' for c in s).split())


def sentences(text):
    return [x.strip() for x in re.split(r'(?<=[।?!])\s+|\n+', text) if x.strip()]


def propose(script, segments):
    """Search monotonically. A proposal is evidence for review, not an assertion."""
    out=[]
    cursor=0
    for sent in sentences(script):
        s=norm(sent)
        ranked=[]
        for start in range(cursor,min(len(segments),cursor+24)):
            combined=''
            for end in range(start,min(len(segments),start+4)):
                combined+=' '+segments[end]['text']
                score=difflib.SequenceMatcher(None,s,norm(combined)).ratio()
                ranked.append((score,start,end))
        ranked.sort(reverse=True)
        best=ranked[0] if ranked else None
        # Near-identical source text is required for a proposal; the margin flags ambiguity.
        if best and best[0]>=0.72:
            score,start,end=best
            rival=next((r for r in ranked[1:] if r[1]!=start and abs(r[1]-start)>1),None)
            margin=score-rival[0] if rival else None
            out.append({'script':sent,'candidateStartSec':segments[start]['start'],'candidateEndSec':segments[end]['end'],'score':round(score,4),'alternativeMargin':round(margin,4) if margin is not None else None,'asrStartSegment':start,'asrEndSegment':end,'status':'unreviewed-candidate'})
            cursor=end+1
        else:
            out.append({'script':sent,'candidateStartSec':None,'candidateEndSec':None,'score':round(best[0],4) if best else None,'status':'unmatched-review-required'})
    return out


def main():
    data=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
    script=Path('inputs/script.txt').read_text(encoding='utf-8-sig')
    result=propose(script,data['segments'])
    dest=Path('audio-analysis/script-match-candidates.json');dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps({'status':'UNREVIEWED CANDIDATES ONLY — no frame timing is locked','rows':result},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('sentence candidates:',len(result),'matched:',sum(r['status']=='unreviewed-candidate' for r in result),'remaining:',sum(r['status']=='unmatched-review-required' for r in result))

if __name__=='__main__': main()
