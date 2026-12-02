"""Shared film dialogue performance and camera-aware Bengali bubble runtime.
Timing proposals are explicitly unverified; final delivery must not call them exact phonemes.
"""
import math,json,sys,re,unicodedata,wave,inspect
from pathlib import Path
from copy import deepcopy
import numpy as np
import build_narration_test_v1 as T
A,M,E=T.A,T.M,T.E
R=T.ROOT
_legsrc=inspect.getsource(A.legs_svg).replace('def legs_svg(', 'def seated_legs_svg(').replace('489+bodydy*.45','444+bodydy*.45')
exec(_legsrc,A.__dict__)
DIRECTIONS={d['dialogueId']:d for d in json.loads((R/'production/full_film_v1/full_dialogue_direction_v1.json').read_text())['dialogues']}
EVIDENCE=json.loads((R/'production/full_film_v1/dialogue_word_evidence_v2.json').read_text())['rows']
DIALOGUES=[]
for r in EVIDENCE:
 if r['proposedStart'] is None:continue
 d=deepcopy(DIRECTIONS[r['id']]);d['start']=r['proposedStart'];d['end']=r['proposedEnd']
 src=r['streamEvidence'][0 if 'very-short' not in r['selectedStream'] else 1];d['words']=src['words']
 # Pages inherit word evidence. Missing anchors use nearest observed word boundary, not equal-time chunks.
 pgs=[];prev=d['start']
 for p in d['bubblePages']:
  words=d['words'][p['scriptWordStart']:p['scriptWordEndExclusive']];obs=[w['audio'] for w in words if w['audio']]
  if not obs:continue
  start=max(prev,obs[0]['start']);end=max(start+.05,obs[-1]['end']);pgs.append(dict(p,start=start,end=end));prev=end
 if pgs:
  pgs[0]['start']=d['start'];pgs[-1]['end']=d['end']
  for p,q in zip(pgs,pgs[1:]):p['end']=q['start']=max(p['start']+.04,min(p['end'],q['start']))
 d['pages']=pgs;DIALOGUES.append(d)
with wave.open(str(R/'inputs/narration.wav'),'rb') as w:PCM=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
# The auditioned proof mouth art; original V4 eyes/brows remain independent of the lip pose.
fs=T.fs.replace('mx=(252 if','mouth_start=len(p)\n mx=(252 if')
insert=''' if c.get('viseme') is not None:
  p=p[:mouth_start];v=c['viseme'];op=float(c.get('speech_open',.8))
  if v=='closed':p += [line(mx-10,240,mx+10,240,lip,2.4)]
  elif v=='mbp':p += [f'<path d="M{mx-10} 239 Q{mx} 244 {mx+10} 239 M{mx-9} 243 Q{mx} 245 {mx+9} 243" fill="none" stroke="{lip}" stroke-width="2"/>']
  elif v=='round':p += [ell(mx,240,6+op*2.5,5+op*7,'#633a36',lip)]
  elif v=='wide':p += [ell(mx,240,9+op*4,3+op*4,'#633a36',lip),rect(mx-7,236,14,3,1,'#fff3dc')]
  elif v=='ltd':p += [ell(mx,241,9,4+op*6,'#633a36',lip),ell(mx,244,6,2,'#b97c6c','none')]
  else:p += [ell(mx,241,9+op*2,4+op*10,'#633a36',lip)]
'''
assert " if e in ('shy','embarrassed','touched'):" in fs
fs=fs.replace(" if e in ('shy','embarrassed','touched'):",insert+" if e in ('shy','embarrassed','touched'):")
exec(fs,A.__dict__);M.face=A.face

def active(t):return next((d for d in DIALOGUES if d['start']<=t<d['end']),None)
def speech_pose(t,d):
 part=PCM[max(0,int((t-.022)*24000)):int((t+.022)*24000)]
 rms=float(np.sqrt(np.mean(part*part))) if len(part) else 0
 if rms<.011:return 'closed',0
 obs=next((w for w in d['words'] if w['audio'] and w['audio']['start']<=t<w['audio']['end']),None)
 if obs is None:return 'closed',0
 w=obs['audio'];chars=[c for c in obs['text'] if '\u0980'<=c<='\u09ff' and c!='্'];frac=(t-w['start'])/max(.001,w['end']-w['start']);c=chars[min(len(chars)-1,int(frac*len(chars)))] if chars else 'আ'
 v='mbp' if c in 'মবপফভ' else ('round' if c in 'উঊুঊূওোৌঔ' else ('wide' if c in 'ইঈিীএেৈঐ' else ('ltd' if c in 'লতদটডনণ' else 'open')))
 edge=min(1,(t-w['start'])/.045,(w['end']-t)/.045)
 return v,max(.12,min(.9,(rms-.006)*8))*max(.25,edge)

def emotion(n,t,fallback):
 d=active(t)
 if d and d['speaker']==n:
  q=(t-d['start'])/(d['end']-d['start']);return d['emotionArc']['anticipation' if q<.12 else ('settle' if q>.87 else 'delivery')]
 return fallback

def blink(t,seed):
 # Same approved irregular system, with periodic-window extension over 16-minute duration.
 epoch=int(t//110);return T.blinklevel(t-epoch*110,seed+epoch*13)

def render_actor(n,t,x,g=995,k=1.23,po=None,emotion_name='neutral',lean=0,nod=0,dy=0,look=0,view='front',feet=None,seed=0,shadow=True,seated=False):
 d=active(t);speaks=bool(d and d['speaker']==n);em=emotion(n,t,emotion_name);M.CURRENT=M.C[n]
 if speaks:M.C[n]['viseme'],M.C[n]['speech_open']=speech_pose(t,d)
 try:
  if seated:
   c=dict(M.C[n],expression=em,blink=blink(t,seed),look=look);poses=po or deepcopy(A.POSES['rest']);torso=A.TORSOS[n]
   if n=='amena':
    torso=torso.replace('M171 320 Q222 306 271 320 L284 538 Q220 550 156 538Z','M171 320 Q222 306 271 320 Q277 365 315 415 Q324 443 310 462 L302 526 Q242 536 192 528 L176 456 Q142 417 157 381Z').replace('M158 526 Q220 536 282 526 L284 538 Q220 550 156 538Z','M192 516 Q247 525 303 514 L302 526 Q242 536 192 528Z')
   if seated=='floor' and n=='amena':
    torso=torso.replace('M171 320 Q222 306 271 320 Q277 365 315 415 Q324 443 310 462 L302 526 Q242 536 192 528 L176 456 Q142 417 157 381Z','M171 320 Q222 306 271 320 Q277 366 317 397 Q360 419 335 435 Q230 467 123 435 Q105 419 149 396Z')
    torso=torso.replace('M192 516 Q247 525 303 514 L302 526 Q242 536 192 528Z','M123 428 Q230 453 335 428 L335 435 Q230 467 123 435Z')
    for foldx in [207,217,227]:torso=torso.replace(f'M{foldx} 374 Q{foldx+2} 438 {foldx+5} 521',f'M{foldx} 374 Q{foldx+7} 409 {foldx+39} 438')
    torso=torso.replace('M248 260 Q262 255 275 274 L270 324 Q234 382 191 413 L174 392 Q225 336 248 260Z','M248 260 Q262 255 275 274 L270 324 Q234 382 191 413 L174 392 Q225 336 248 260Z')
    leg=''
   else:
    feet=feet or ([(239,553),(287,553)] if n=='amena' else [(118,553),(173,553)])
    leg=A.seated_legs_svg(n,feet,dy,2)
   hd=A.angle_head(c,view);body=torso+''.join(A.arm_svg(c,j,p,False) for j,p in enumerate(poses));s=leg+f'<g transform="translate(0 {dy}) rotate({lean} 220 409)">{body}<g transform="rotate({nod} 220 254)">{hd}</g></g>'
   ns=n+'seated'+str(seed);s=re.sub(r'id="([^"]+)"',lambda m:'id="'+ns+'-'+m.group(1)+'"',s);s=re.sub(r'url\(#([^\)]+)\)',lambda m:'url(#'+ns+'-'+m.group(1)+')',s)
   s=f'<g transform="translate({x-220*k} {g-569*k}) scale({k})">{s}</g>'
  else:
   s=A.actor(n,t,x,ground=g,scale=k,poses=po,emotion=em,lean=lean,nod=nod,bodydy=dy,look=look,view=view,feet=feet,isblink=blink(t,seed),ident='film'+str(seed))
  if shadow:s=T.contact_shadow(n,x,g,k,feet)+s
 finally:M.C[n].pop('viseme',None);M.C[n].pop('speech_open',None)
 headtop=g-(569-86)*k;headbottom=g-(569-282)*k
 if M.C[n].get('child'):headtop=g-(474.5-86)*k;headbottom=g-(474.5-282)*k
 return s,{'name':n,'x':x,'face':[x-105*k,headtop-abs(nod)*k*.5,x+105*k,headbottom+abs(nod)*k*.5],'talking':speaks}

def measure(text,size):
 b=E.hb.Buffer();b.add_str(text);b.guess_segment_properties();E.hb.shape(E.hbfont,b);return sum(p.x_advance for p in b.glyph_positions)*size/E.UPM

def wrap(text,maxwidth,size=33):
 lines=[];row=''
 for word in text.split():
  trial=(row+' '+word).strip()
  if row and measure(trial,size)>maxwidth:lines.append(row);row=word
  else:row=trial
 if row:lines.append(row)
 return lines

def overlap(a,b):return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
def bubble(t,cast,camera,extra_faces=()):
 d=active(t)
 if not d:return '',None
 speaker=next((a for a in cast if a['name']==d['speaker']),None)
 if not speaker:return '',{'dialogue':d['dialogueId'],'speaker_visible':False}
 page=next((p for p in d['pages'] if p['start']<=t<p['end']),None)
 if page is None:return '',None
 cx,cy,z=camera;cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));vl,vt=cx-cw/2,cy-ch/2
 target=speaker['x'];faces=[a['face'] for a in cast]+list(extra_faces);choices=[];tipx=target;tipy=speaker['face'][1]-18
 def safe_segment(x1,y1,x2,y2,face):
  for q in np.linspace(0,1,45):
   xx=x1+(x2-x1)*q;yy=y1+(y2-y1)*q
   if face[0]-9<xx<face[2]+9 and face[1]-10<yy<face[3]+10:return False
  return True
 for width in [min(760,cw-60),min(620,cw-60),min(500,cw-60)]:
  size=33;ll=wrap(page['text'],width-60,size)
  while len(ll)>3 and size>27:size-=2;ll=wrap(page['text'],width-60,size)
  height=30+len(ll)*(size+10)
  for x in [max(vl+24,min(vl+cw-width-24,target-width*.5)),vl+24,vl+cw-width-24]:
   for y in [vt+22,vt+138,vt+220,vt+290]:
    box=[x,y,x+width,y+height]
    if box[3]>vt+ch-24 or box[3]>tipy-12:continue
    base=max(x+32,min(x+width-32,tipx))
    if all(not overlap(box,[ff[0]-14,ff[1]-16,ff[2]+14,ff[3]+16]) and safe_segment(base-15,y+height,tipx,tipy,ff) and safe_segment(base+15,y+height,tipx,tipy,ff) for ff in faces):
     choices.append((abs((x+width/2)-target)*.10+abs(tipy-(y+height))*.2+(760-width)*.17,x,y,width,height,ll,size))
 if not choices:raise AssertionError(('No face-safe speech bubble and pointer layout',t,d['dialogueId'],camera,faces))
 _,x,y,width,height,ll,size=min(choices,key=lambda c:c[0]);base=max(x+32,min(x+width-32,tipx));alpha=max(0,min(1,(t-d['start'])/.08,(d['end']-t)/.10))
 out=f'<g opacity="{alpha}" data-dialogue="{d["dialogueId"]}" data-speaker="{d["speaker"]}">'+E.path(f'M{base-15} {y+height-3}L{tipx} {tipy}L{base+15} {y+height-3}Z','#fff3d4','#584936',2.5)+E.rect(x,y,width,height,'#fff3d4',20,'#584936',2.5)
 for j,line in enumerate(ll):out+=E.label(line,x+width/2,y+size+13+j*(size+10),size,'#3b3930',True)
 out+='</g>'
 return out,{'dialogue':d['dialogueId'],'speaker':d['speaker'],'speaker_visible':True,'face_collisions':0,'page':page['text']}
