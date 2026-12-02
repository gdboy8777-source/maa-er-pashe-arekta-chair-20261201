"""Monotonic transcript comparison for full-film dialogue timing candidates.
Not a forced aligner, not phoneme timings, not a listening-verification attestation.
"""
from pathlib import Path
import json,re,unicodedata,difflib,hashlib
R=Path(__file__).resolve().parents[1];O=R/'production/full_film_v1';O.mkdir(parents=True,exist_ok=True)
text=(R/'inputs/script.txt').read_text(encoding='utf-8-sig');paragraphs=[p.strip() for p in text.splitlines() if p.strip()]
draft=json.loads((R/'production/dialogue_script_draft.json').read_text())
assert len(paragraphs)==draft['paragraphCount']

def norm(t,loose=False):
 t=unicodedata.normalize('NFC',t).translate(str.maketrans({'য়':'য','ড়':'র','ঢ়':'র','শ':'স','ষ':'স','ণ':'ন','ৎ':'ত'}))
 if loose:return ''.join(c for c in t if unicodedata.category(c).startswith('L'))
 return ''.join(c for c in t if unicodedata.category(c)[0] in 'LMN')

streams={}
for kind in ['short-window-unreviewed','very-short-unreviewed']:
 words=[]
 for p in sorted((R/'audio-analysis'/kind).glob('group-*.json')):
  for r in json.loads(p.read_text())['regions']:
   for seg in r['segments']:
    for w in seg.get('words',[]):
     mid=(w['start']+w['end'])/2
     if r['nominal_start']<=mid<r['nominal_end'] and w['end']>w['start']:
      words.append(dict(w,region_start=r['nominal_start'],region_end=r['nominal_end']))
 words.sort(key=lambda w:(w['start'],w['end']))
 streams[kind]=words

def script_chars(loose):
 out='';lookup={};origin=[]
 for pi,p in enumerate(paragraphs,1):
  for ci,c in enumerate(p):
   n=norm(c,loose)
   if n:lookup[pi,ci]=len(out);out+=n;origin.extend([(pi,ci)]*len(n))
 return out,lookup,origin

def align(kind,loose):
 script,lookup,origin=script_chars(loose);hyp='';times=[]
 for w in streams[kind]:
  q=norm(w['word'],loose)
  for j,c in enumerate(q):
   hyp+=c;times.append((w['start']+(w['end']-w['start'])*j/len(q),w['start']+(w['end']-w['start'])*(j+1)/len(q),w['word']))
 sm=difflib.SequenceMatcher(None,script,hyp,autojunk=False);mapped={};blocks=sm.get_matching_blocks()
 for a,b,n in blocks:
  for j in range(n):mapped[a+j]=times[b+j]
 rows=[]
 for i,d in enumerate(draft['rows']):
  inds=[lookup[d['paragraph'],c] for c in range(d['startCharacter'],d['endCharacterExclusive']) if (d['paragraph'],c) in lookup]
  exact=[(ind,mapped[ind]) for ind in inds if ind in mapped]
  if not exact:rows.append({'id':f'D{i+1:03}','match':False});continue
  # Matching character times, NOT invented timings for missing speech.
  start=exact[0][1][0];end=exact[-1][1][1]
  coverage=len(exact)/max(1,len(inds));edge=max(exact[0][0]-inds[0],inds[-1]-exact[-1][0])
  rows.append({'id':f'D{i+1:03}','match':True,'start':round(start,3),'end':round(end,3),'character_match_fraction':round(coverage,3),'unmatched_edge_characters':edge,'first_asr_word':exact[0][1][2],'last_asr_word':exact[-1][1][2]})
 return rows,{'kind':kind,'loose':loose,'script_chars':len(script),'asr_chars':len(hyp),'matched_chars':len(mapped),'words':len(streams[kind])}

runs=[];stats=[]
for kind in streams:
 for loose in [False,True]:
  rows,st=align(kind,loose);runs.append(rows);stats.append(st);print(st,flush=True)
rows=[]
for i,d in enumerate(draft['rows']):
 cand=[run[i] for run in runs if run[i]['match']];starts=sorted(c['start'] for c in cand);ends=sorted(c['end'] for c in cand)
 start=starts[len(starts)//2] if starts else None;end=ends[len(ends)//2] if ends else None
 spread=max(starts)-min(starts) if starts else None;endspread=max(ends)-min(ends) if ends else None
 review=[]
 if spread is None or spread>.4:review.append('start-boundary disagreement')
 if endspread is None or endspread>.4:review.append('end-boundary disagreement')
 if any(c['character_match_fraction']<.65 for c in cand):review.append('weak transcript match')
 if start is not None and (end-start)>len(d['scriptDialogue'])/3:review.append('implausibly long dialogue span')
 rows.append(dict(d,id=f'D{i+1:03}',speaker='rakib' if d['speaker']=='rakib_adult' else d['speaker'],audioStartSec=start,audioEndSec=end,comparisonCandidates=cand,boundaryReviewFlags=review,listeningVerified=False,phonemeAligned=False,status='unverified comparison candidate; NOT render lock'))
for a,b in zip(rows,rows[1:]):
 if a['audioEndSec'] and b['audioStartSec'] and a['audioEndSec']>b['audioStartSec']:
  a['boundaryReviewFlags'].append('overlaps next dialogue');b['boundaryReviewFlags'].append('overlaps previous dialogue')
result={'status':'full dialogue timing comparison; not production-locked','all_dialogues':len(rows),'boundary_flagged_dialogues':sum(bool(d['boundaryReviewFlags']) for d in rows),'listening_verified_dialogues':0,'all_render_ready':False,'policy':'Only the character assigned to a direct dialogue speaks, even though all voice audio is one narrator. Narration does not lip sync.','comparison_stats':stats,'source_sha256':hashlib.sha256((R/'inputs/narration.wav').read_bytes()).hexdigest(),'rows':rows}
(O/'dialogue_timing_candidates.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
md=['# Full-film dialogue timing audit — not a render lock','',f"{len(rows)} dialogue blocks; {result['boundary_flagged_dialogues']} flagged for boundary/transcript review; zero listening-verified.",'','| ID | Character | Candidate start/end | Flags |','|---|---|---|---|']
for d in rows:md.append(f"| {d['id']} | {d['speaker']} | {d['audioStartSec']}–{d['audioEndSec']} | {'; '.join(d['boundaryReviewFlags']) or 'Cross-run agreement only; listening still required'} |")
(O/'Dialogue_Timing_Audit.md').write_text('\n'.join(md)+'\n')
print({k:v for k,v in result.items() if k not in ['rows','comparison_stats']})
