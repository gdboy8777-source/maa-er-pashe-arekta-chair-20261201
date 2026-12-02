"""Fail closed: never assemble an incomplete full film or substitute diagnostic slates."""
from pathlib import Path
import json,re,shutil,hashlib,sys
R=Path(__file__).resolve().parents[1];code=(R/'src/film.tsx').read_text();parts=[]
for sid,a,b,filename,implemented in re.findall(r"id: '([^']+)', from: (\d+), until: (\d+|FILM_FRAMES), file: '([^']+)', implemented: (true|false)",code):
 parts.append({'id':sid,'from':int(a),'until':22748 if b=='FILM_FRAMES' else int(b),'file':filename,'implemented':implemented=='true'})
assert len(parts)==7 and parts[0]['from']==0 and parts[-1]['until']==22748
assert all(a['until']==b['from'] for a,b in zip(parts,parts[1:]))
errors=[];verified=[]
for p in parts:
 q=R/'production/full_film_v1'/p['id'].replace('-','_')/'verification.json'
 if not p['implemented']:errors.append(p['id']+': animation implementation incomplete');continue
 if not q.is_file():errors.append(p['id']+': completed render/QC receipt missing');continue
 receipt=json.loads(q.read_text());source=q.parent/receipt['file']
 if not receipt.get('technicalPassed') or not receipt.get('dialogueTimingReviewed') or not receipt.get('artisticReviewComplete'):errors.append(p['id']+': technical/timing/artistic review incomplete');continue
 if receipt['frames']!=p['until']-p['from']:errors.append(p['id']+': frame count mismatch');continue
 if not source.is_file() or hashlib.sha256(source.read_bytes()).hexdigest()!=receipt['sha256']:errors.append(p['id']+': missing or changed render');continue
 verified.append((source,R/'public'/p['file']))
if errors:
 print('Final Remotion assembly BLOCKED (no placeholder film will be generated):\n'+'\n'.join(errors));sys.exit(2)
for source,dest in verified:dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
shutil.copyfile(R/'inputs/narration.wav',R/'public/film/original-narration.wav')
print('All seven reviewed sequences and original narration prepared for final Remotion composition.')
