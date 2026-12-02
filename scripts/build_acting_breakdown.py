"""Extract storyboard action/camera/acting notes into untimed planning data.
Source wording is preserved; older lip-sync restrictions are superseded by the user.
"""
import hashlib,json,re
from pathlib import Path
PAT=re.compile(r'^- \*\*(.+?):\*\*\s*',re.M)

def extract(text):
    matches=list(PAT.finditer(text));out=[]
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else len(text)
        out.append({'heading':m.group(1),'text':text[m.end():end].strip()})
    return out

def generate(panels):
    result=[]
    conflicts={f'S{i:02d}' for i in (21,22,23,57,80,81,82)}
    for panel in panels:
        parts=extract(panel['sourceText']);headings={p['heading'].lower() for p in parts}
        if not parts or 'frame/shot' not in headings:raise ValueError('missing shot description: '+panel['shotId'])
        result.append({'shotId':panel['shotId'],'title':panel['title'],'sections':parts,
           'audioStartSec':None,'audioEndSec':None,'startFrame':None,'endFrame':None,'timingStatus':'not aligned',
           'dialoguePolicy':'Character dialogue may lip-sync even with a single narrator; narration-only never automatically lip-syncs. Confirm actual speaker and words by listening.',
           'continuityReviewRequired':panel['shotId'] in conflicts})
    ids=[x['shotId'] for x in result]
    if len(ids)!=84 or len(set(ids))!=84:raise ValueError('expected 84 unique shots')
    return result

def main():
    p=Path('production/storyboard_panels.json');b=p.read_bytes();out={'status':'UNREVIEWED UNTIMED STORYBOARD EXTRACTION; not an approved plan or sync map',
      'sourceSha256':hashlib.sha256(b).hexdigest(),'warning':'Sections reproduce source text including older lip-sync notes. User direction supersedes conflicting source wording. Continuity and actual audio must be reviewed.',
      'shots':generate(json.loads(b))}
    Path('production/acting_breakdown_unaligned.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Extracted',len(out['shots']),'untimed shot breakdowns.')
if __name__=='__main__':main()
