"""Global transcript-to-ASR word DP. Hypothesis comparison, NOT acoustic forced alignment.
Dependencies: numpy, rapidfuzz (runtime venv).
Preserves original word boundaries instead of inventing character-fraction boundaries.
"""
from pathlib import Path
import json,re,unicodedata,hashlib
import numpy as np
from rapidfuzz import process,fuzz
R=Path(__file__).resolve().parents[1];O=R/'production/full_film_v1';O.mkdir(exist_ok=True,parents=True)
paragraphs=[p.strip() for p in (R/'inputs/script.txt').read_text(encoding='utf-8-sig').splitlines() if p.strip()]
draft=json.loads((R/'production/dialogue_script_draft.json').read_text())['rows']
def norm(s):
 s=unicodedata.normalize('NFC',s).translate(str.maketrans({'য়':'য','ড়':'র','ঢ়':'র','শ':'স','ষ':'স','ণ':'ন','ৎ':'ত'}))
 return ''.join(c for c in s if unicodedata.category(c)[0] in 'LMN')
script=[]
for pi,p in enumerate(paragraphs,1):
 for m in re.finditer(r'\S+',p):
  q=norm(m.group())
  if q:script.append({'paragraph':pi,'char_start':m.start(),'char_end':m.end(),'text':m.group(),'normalized':q})
def solve(sim,split,merge):
 n,m=sim.shape;prev=np.arange(m+1,dtype=np.float32)*(-.95);trace=np.zeros((n+1,m+1),dtype=np.uint8);trace[0,:]=2;trace[:,0]=1
 prev2=prev.copy()
 for i in range(1,n+1):
  cur=np.empty(m+1,dtype=np.float32);cur[0]=-i*.95
  for j in range(1,m+1):
   s=sim[i-1,j-1]/100.;ms=(4*s-1.6) if s>=.5 else -1.65
   best=prev[j-1]+ms;which=0
   if prev[j]-.95>best:best=prev[j]-.95;which=1
   if cur[j-1]-.95>best:best=cur[j-1]-.95;which=2
   if j>=2 and split[i-1,j-2]>=65:
    candidate=prev[j-2]+4.8*(split[i-1,j-2]/100.)-2.0
    if candidate>best:best=candidate;which=3
   if i>=2 and merge[i-2,j-1]>=65:
    candidate=prev2[j-1]+4.8*(merge[i-2,j-1]/100.)-2.0
    if candidate>best:best=candidate;which=4
   cur[j]=best;trace[i,j]=which
  prev2=prev;prev=cur
 return trace,float(prev[m])
def run(kind):
 words=[]
 for p in sorted((R/'audio-analysis'/kind).glob('group-*.json')):
  for region in json.loads(p.read_text())['regions']:
   for seg in region['segments']:
    for w in seg.get('words',[]):
     if region['nominal_start']<=(w['start']+w['end'])/2<region['nominal_end'] and w['end']>w['start'] and norm(w['word']):words.append(dict(w,normalized=norm(w['word'])))
 words.sort(key=lambda w:(w['start'],w['end']))
 sim=process.cdist([w['normalized'] for w in script],[w['normalized'] for w in words],scorer=fuzz.ratio,dtype=np.float32,workers=1)
 split=process.cdist([w['normalized'] for w in script],[words[j]['normalized']+words[j+1]['normalized'] for j in range(len(words)-1)],scorer=fuzz.ratio,dtype=np.float32,workers=1)
 merge=process.cdist([script[i]['normalized']+script[i+1]['normalized'] for i in range(len(script)-1)],[w['normalized'] for w in words],scorer=fuzz.ratio,dtype=np.float32,workers=1)
 trace,score=solve(sim,split,merge);i,j=len(script),len(words);mapping={}
 while i or j:
  choice=trace[i,j]
  if choice==0:
   i-=1;j-=1
   if sim[i,j]>=50:mapping[i]={'asr_word':words[j]['word'].strip(),'start':words[j]['start'],'end':words[j]['end'],'lexical_similarity':round(float(sim[i,j])/100,3)}
  elif choice==1:i-=1
  elif choice==2:j-=1
  elif choice==3:
   i-=1;j-=2
   mapping[i]={'asr_word':words[j]['word'].strip()+' '+words[j+1]['word'].strip(),'start':words[j]['start'],'end':words[j+1]['end'],'lexical_similarity':round(float(split[i,j])/100,3),'match_group':'one script word to two ASR words'}
  else:
   i-=2;j-=1
   for si in [i,i+1]:mapping[si]={'asr_word':words[j]['word'].strip(),'start':words[j]['start'],'end':words[j]['end'],'lexical_similarity':round(float(merge[i,j])/100,3),'match_group':'two script words share one ASR boundary','script_group':[i,i+1]}
 aligned=[dict(w,audio=mapping.get(i)) for i,w in enumerate(script)]
 def section(indices):
  matches=[aligned[i] for i in indices if aligned[i]['audio']]
  return {'start':matches[0]['audio']['start'] if matches else None,'end':matches[-1]['audio']['end'] if matches else None,'token_coverage':round(len(matches)/max(1,len(indices)),3),'mean_similarity':round(float(np.mean([w['audio']['lexical_similarity'] for w in matches])),3) if matches else 0,'first_word_matched':bool(indices and aligned[indices[0]]['audio']),'last_word_matched':bool(indices and aligned[indices[-1]]['audio']),'words':[aligned[i] for i in indices]}
 dialogues=[]
 for k,d in enumerate(draft,1):
  inds=[i for i,w in enumerate(script) if w['paragraph']==d['paragraph'] and w['char_start']<d['endCharacterExclusive'] and w['char_end']>d['startCharacter']]
  dialogues.append(dict(id=f'D{k:03}',speaker='rakib' if d['speaker']=='rakib_adult' else d['speaker'],scriptDialogue=d['scriptDialogue'],**section(inds)))
 paras=[dict(paragraph=p,text=paragraphs[p-1],**section([i for i,w in enumerate(script) if w['paragraph']==p])) for p in range(1,len(paragraphs)+1)]
 out={'method':'global monotonic fuzzy-word DP against pre-existing ASR; not acoustic forced alignment','stream':kind,'score':score,'script_words':len(script),'asr_words':len(words),'matched_words':len(mapping),'dialogues':dialogues,'paragraphs':paras,'listening_verified':False,'production_locked':False}
 (O/f'word_alignment_v2_{kind}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(kind,len(script),len(words),len(mapping),flush=True);return out
runs=[run(k) for k in ['short-window-unreviewed','very-short-unreviewed']]
rows=[]
for a,b in zip(runs[0]['dialogues'],runs[1]['dialogues']):
 def quality(x):return x['token_coverage']*.6+x['mean_similarity']*.2+.1*x['first_word_matched']+.1*x['last_word_matched']
 best=max([a,b],key=quality);flags=[]
 if a['start'] is None or b['start'] is None:flags.append('missing stream evidence')
 else:
  if abs(a['start']-b['start'])>.35:flags.append('start disagreement')
  if abs(a['end']-b['end'])>.35:flags.append('end disagreement')
 if best['token_coverage']<.85:flags.append('missing script words')
 if not best['first_word_matched'] or not best['last_word_matched']:flags.append('unmatched boundary word')
 if best['mean_similarity']<.85:flags.append('lexical disagreement')
 for edge in [best['words'][0],best['words'][-1]]:
  if edge['audio'] and edge['audio'].get('script_group'):
   members=edge['audio']['script_group'];pno=edge['paragraph'];lo=min(w['char_start'] for w in [script[i] for i in members]);hi=max(w['char_end'] for w in [script[i] for i in members]);orig=draft[int(a['id'][1:])-1]
   if lo<orig['startCharacter'] or hi>orig['endCharacterExclusive']+1:flags.append('boundary inside shared ASR token; acoustic review required')
 rows.append({'id':a['id'],'speaker':a['speaker'],'scriptDialogue':a['scriptDialogue'],'proposedStart':best['start'],'proposedEnd':best['end'],'selectedStream':runs[0]['stream'] if best is a else runs[1]['stream'],'evidenceQualityScore':round(quality(best),3),'reviewFlags':flags,'streamEvidence':[a,b],'listeningVerified':False,'phonemeAligned':False,'renderLocked':False})
for a,b in zip(rows,rows[1:]):
 if a['proposedEnd'] and b['proposedStart'] and a['proposedEnd']>b['proposedStart']:a['reviewFlags'].append('overlap next dialogue');b['reviewFlags'].append('overlap previous dialogue')
out={'status':'V2 evidence proposals only; no inferred timing promoted to verified','source_sha256':hashlib.sha256((R/'inputs/narration.wav').read_bytes()).hexdigest(),'dialogueCount':len(rows),'flaggedCount':sum(bool(x['reviewFlags']) for x in rows),'productionLocked':False,'rows':rows}
(O/'dialogue_word_evidence_v2.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
md=['# Dialogue word evidence V2','', 'Global monotonic script/ASR word matching. Original ASR word boundaries, not character-fraction boundaries. Neither ASR stream is independent listening or phoneme evidence. No render lock.','', '| ID | Speaker | Short stream | Very-short stream | Proposed | Review |','|---|---|---|---|---|---|']
for d in rows:
 a,b=d['streamEvidence'];md.append(f"| {d['id']} | {d['speaker']} | {a['start']}–{a['end']} | {b['start']}–{b['end']} | {d['proposedStart']}–{d['proposedEnd']} | {'; '.join(d['reviewFlags']) or 'agreement only; audio verification pending'} |")
(O/'Dialogue_Word_Evidence_V2.md').write_text('\n'.join(md)+'\n');print('flagged',out['flaggedCount'],flush=True)
