"""Feature implementation proof on original 40–72s, not the full film.
Single narrator role-dialogue lip sync; speaker-anchored collision-tested Bangla bubbles.
Word-timed viseme candidates, not independently verified phoneme alignment.
"""
from pathlib import Path
import sys,math,json,wave,subprocess,re,inspect
from copy import deepcopy
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import build_narration_test_v1 as T
A=T.A;M=T.M;E=T.E;R=T.ROOT
O=R/'approvals/dialogue_fx_proof_v1';O.mkdir(parents=True,exist_ok=True)
(O/'stills').mkdir(exist_ok=True)
# Extend only the local face function, preserving model identity and skin-coloured blink lids.
fs=T.fs.replace("mx=(252 if", "mouth_start=len(p)\n mx=(252 if")
insert=''' if c.get('viseme') is not None:
  p=p[:mouth_start];v=c['viseme'];op=float(c.get('speech_open',.8))
  if v=='closed':p += [line(mx-10,240,mx+10,240,lip,2.4)]
  elif v=='mbp':p += [f'<path d="M{mx-10} 239 Q{mx} 244 {mx+10} 239 M{mx-9} 243 Q{mx} 245 {mx+9} 243" fill="none" stroke="{lip}" stroke-width="2"/>']
  elif v=='round':p += [ell(mx,240,6+op*2.5,5+op*7,'#633a36',lip)]
  elif v=='wide':p += [ell(mx,240,9+op*4,3+op*4,'#633a36',lip),rect(mx-7,236,14,3,1,'#fff3dc')]
  elif v=='fv':p += [f'<path d="M{mx-12} 238 Q{mx} 248 {mx+12} 238 Z" fill="#633a36"/>',rect(mx-8,238,16,3,1,'#fff3dc')]
  elif v=='ltd':p += [ell(mx,241,9,4+op*6,'#633a36',lip),ell(mx,244,6,2,'#b97c6c','none')]
  else:p += [ell(mx,241,9+op*2,4+op*10,'#633a36',lip)]
'''
fs=fs.replace(" if e in ('shy','embarrassed','touched'):",insert+" if e in ('shy','embarrassed','touched'):")
exec(fs,A.__dict__);M.face=A.face
DIALOGUES=[
 {'id':'D001','speaker':'amena','start':42.32,'end':44.64,'pages':[(42.32,44.64,'মিতু, তুই কি আসতেছিস না মা?')]},
 {'id':'D002','speaker':'mitu','start':47.98,'end':53.30,'pages':[(47.98,49.36,'না আম্মা।'),(49.36,51.56,'আজকে শরীরটা ভালো লাগতেছে না।'),(51.56,53.30,'আমি যাইতে পারব না।')]},
 {'id':'D003','speaker':'amena','start':59.78,'end':71.45,'pages':[(59.78,63.67,'আচ্ছা। রোদের মধ্যে বাইর হওয়ার দরকার নাই।'),(63.67,66.19,'পিউরে সময়মতো খাওয়াইয়া দিস।'),(66.19,69.89,'আর শোন, ফ্রিজে মাছ রাখা আছে,'),(69.89,71.45,'তোর জামাইরে রান্না কইরা দিস।')]}
]
WORDS=[]
# Select core-owned word hypotheses, so overlapping ASR windows are not concatenated twice.
for p in sorted((R/'audio-analysis/short-window-unreviewed').glob('group-*.json')):
 for region in json.loads(p.read_text())['regions']:
  for seg in region['segments']:
   for w in seg.get('words',[]):
    if region['nominal_start'] <= (w['start']+w['end'])/2 < region['nominal_end'] and w['end']>w['start'] and w['word'].strip():WORDS.append(w)
with wave.open(str(R/'inputs/narration.wav'),'rb') as w:PCM=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float32)/32768
STATE={'t':0,'actors':[],'speaking':[]};CHECKS=[]
oldactor=T.actor;oldsvg=T.svg_layer

def active(t):return next((d for d in DIALOGUES if d['start']<=t<d['end']),None)
def viseme(t):
 part=PCM[max(0,int((t-.025)*24000)):int((t+.025)*24000)]
 rms=float(np.sqrt(np.mean(part*part))) if len(part) else 0
 if rms<.011:return 'closed',0
 w=next((w for w in WORDS if w['start']<=t<w['end']),None)
 if not w:return 'closed',0
 letters=[c for c in w['word'] if '\u0980'<=c<='\u09ff'];q=(t-w['start'])/(w['end']-w['start']);c=letters[min(len(letters)-1,int(q*len(letters)))] if letters else 'আ'
 v='mbp' if c in 'মবপফভ' else ('round' if c in 'উঊুঊূওোৌঔ' else ('wide' if c in 'ইঈিীএেৈঐ' else ('ltd' if c in 'লতদটডনণ' else 'open')))
 return v,min(1,max(.18,(rms-.008)*8))

def acting(n,t,x,g=995,k=1.23,po=None,**kw):
 d=active(t);speaks=d is not None and d['speaker']==n
 STATE['actors'].append({'name':n,'x':x,'ground':g,'scale':k,'face':[x-103*k,g-(569-86)*k,x+103*k,g-(569-282)*k]})
 if speaks:
  v,op=viseme(t);M.C[n]['viseme']=v;M.C[n]['speech_open']=op;STATE['speaking'].append(n)
 try:return oldactor(n,t,x,g,k,po,**kw)
 finally:M.C[n].pop('viseme',None);M.C[n].pop('speech_open',None)
T.actor=acting
# Reserve real on-screen headroom: the old camera crop would cut off world-space bubbles.
scene_source=inspect.getsource(T.scene)
scene_source=scene_source.replace('camera=(1095,635,1.35+.035*ramp(u,0,dur))','camera=(1095,635,1.20)')
scene_source=scene_source.replace('camera=(1285,645,1.40+.045*ramp(u,0,dur))','camera=(1285,645,1.23)')
exec(scene_source,T.__dict__)


def measure(s,size):
 b=E.hb.Buffer();b.add_str(s);b.guess_segment_properties();E.hb.shape(E.hbfont,b)
 return sum(p.x_advance for p in b.glyph_positions)*size/E.UPM

def lines(s,width,size=35):
 out=[];row=''
 for word in s.split():
  cand=(row+' '+word).strip()
  if row and measure(cand,size)>width:out.append(row);row=word
  else:row=cand
 if row:out.append(row)
 return out

def overlap(a,b):return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
def additions(f):
 t=STATE['t'];actors=STATE['actors'];d=active(t);fx=''
 kitchen=any(a['name']=='mitu' for a in actors)
 # Light-ray shapes and 12 moving motes are actual animated objects, not texture/noise.
 if kitchen:
  fx+=E.path('M1355 540L1655 540L1850 1000L1145 1000Z','#f8e5ad','none',0).replace('/>',' fill-opacity=".045"/>')
  for j in range(12):
   xx=1320+(j*79%430)+14*math.sin(t*.24+j);yy=555+((j*71+t*(7+j%3))%385)
   fx+=f'<ellipse cx="{xx}" cy="{yy}" rx="{1.4+j%3*.3}" ry="{1.4+j%3*.3}" fill="#ffedc4" fill-opacity="{.13+.13*math.sin(t*.7+j)**2}" stroke="none"/>'
 else:
  for j in range(10):
   xx=310+(j*87%390)+12*math.sin(t*.23+j);yy=610+((j*61+t*(6+j%2))%315)
   fx+=f'<circle cx="{xx}" cy="{yy}" r="1.7" fill="#fce6af" fill-opacity=".25" stroke="none"/>'
  # Steam belongs to fresh service tea at x900; NEVER the cracked memory/display cup.
  for j in range(3):
   rise=(t*.27+j*.33)%1;xx=900+15*math.sin(t*.9+j);yy=785-66*rise
   fx+=f'<path d="M{xx} {yy}q-13-14 0-28t0-25" fill="none" stroke="#f7e8cf" stroke-width="3.2" stroke-opacity="{.22*math.sin(math.pi*rise)}"/>'
 bubble=''
 if d:
  speaker=next((a for a in actors if a['name']==d['speaker']),None)
  assert speaker is not None,('missing visible speaker',t,d)
  pg=next(p for p in d['pages'] if p[0]<=t<p[1]);ll=lines(pg[2],668,35);assert len(ll)<=3
  width=732;height=34+len(ll)*47
  z=1.20 if kitchen else 1.23;cx,cy=(1095,635) if kitchen else (1285,645);cw=1920/z;ch=1080/z
  cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));vl,vt=cx-cw/2,cy-ch/2
  x=max(vl+28,min(vl+cw-width-28,speaker['x']-width*.5));y=vt+24
  assert x>=vl and y>=vt and x+width<=vl+cw and y+height<=vt+ch
  rect=[x,y,x+width,y+height]
  for a in actors:
   face=[a['face'][0]-18,a['face'][1]-18,a['face'][2]+18,a['face'][3]+18]
   assert not overlap(rect,face),('bubble-face collision',t,d['id'],a)
  tipx=speaker['x'];tipy=speaker['face'][1]-16;base=max(x+45,min(x+width-45,tipx));alpha=min(1,(t-d['start'])/.10,(d['end']-t)/.12)
  bubble=f'<g data-speaker="{d["speaker"]}" opacity="{max(0,alpha)}">'+E.path(f'M{base-19} {y+height-4}L{tipx} {tipy}L{base+19} {y+height-4}Z','#fff3d4',INK if False else '#584936',2.5)+E.rect(x,y,width,height,'#fff3d4',22,'#584936',2.5)
  for j,line in enumerate(ll):bubble+=E.label(line,x+width/2,y+49+j*49,35,'#3b3930',True)
  bubble+='</g>'
  assert STATE['speaking']==[d['speaker']],(t,STATE)
  CHECKS.append({'time':round(t,4),'dialogue':d['id'],'speaker':d['speaker'],'face_collisions':0,'pointer_tip':[tipx,tipy],'speaker_head_top':speaker['face'][1]})
 else:assert not STATE['speaking']
 return oldsvg(fx+f+bubble)
T.svg_layer=additions

def frame(t):
 STATE.update(t=t,actors=[],speaking=[]);im,s,i=T.scene(t);return im

def main():
 T.prepare();start,end=40.,72.;FPS=24;N=round((end-start)*FPS)
 path=O/'Dialogue_Lipsync_Bubble_FX_Proof_32s.mp4';silent=O/'silent.mp4'
 cmd=[T.FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)]
 log=open(O/'encode.log','w');p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=log,stderr=log)
 for i in range(N):
  t=start+i/FPS;im=frame(t);p.stdin.write(im.tobytes())
  if i in [0,61,88,116,205,245,320,461,520,565,615,690,747]:im.save(O/'stills'/f'{t:.3f}s.jpg',quality=94)
  if i%120==0:print(i,N,flush=True)
 p.stdin.close();assert p.wait()==0;log.close()
 # Use already narration-dominant 120-second test mix; no added loud FX or music.
 subprocess.run([T.FF,'-y','-i',str(silent),'-ss',str(start),'-i',str(R/'approvals/narration_test_v1/narration_and_low_sfx.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(end-start),'-movflags','+faststart',str(path)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'mux.log','w'))
 data={'status':'feature proof only, not the full film','source_audio_range':[40,72],'frames':N,'fps':24,'speaker_only_lip_sync_checked':True,'bubble_face_collisions':0,'pointer_above_correct_head_checked':True,'word_timed_viseme_candidates_not_verified_phonemes':True,'dialogue_checks':CHECKS}
 (O/'feature_checks.json').write_text(json.dumps(data,indent=2));print('DONE',path,path.stat().st_size,flush=True)
if __name__=='__main__':main()
