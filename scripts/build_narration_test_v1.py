"""Two-minute SVG acting test, original narration, restrained original procedural foley.
Uses V3 sets and pinned V4 spline rig. Not final film/picture lock or phoneme sync.
Usage: python scripts/build_narration_test_v1.py --stills | --render
"""
from pathlib import Path
import sys,math,json,re,inspect,time,subprocess,wave,argparse,hashlib
import xml.etree.ElementTree as ET
from io import BytesIO
from copy import deepcopy
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'vendor/reference-assets/src'))
# Legacy sandbox dependency fallback only; normal installations import from the active venv.
if Path('/home/user/video_tools').is_dir():sys.path.insert(0,'/home/user/video_tools')
import animation as A,models as M,cairosvg,imageio_ffmpeg
import build_environment_review_v1 as E
O=ROOT/'approvals/narration_test_v1';O.mkdir(parents=True,exist_ok=True)
for d in ['stills','source_frames','cache']:(O/d).mkdir(exist_ok=True)
W,H,FPS,DURATION=1920,1080,24,120
FF=imageio_ffmpeg.get_ffmpeg_exe()
# Local patch only; never edit the pinned character library. Blink closes smoothly.
fs=(ROOT/'vendor/reference-assets/src/audited_face_v4.py').read_text();fs=fs[fs.index('def face('):]
fs=fs.replace("closed=e in ('joy','laugh','relief','sobbing')","closed=e in ('joy','laugh','relief','sobbing') or c.get('blink',False)")
fs=fs.replace('# Skin-colour eyelid surround',"dx+=c.get('look',0);dy+=c.get('look_y',0)\n  # Skin-colour eyelid surround")
fs=fs.replace("or c.get('blink',False)","or float(c.get('blink',0))>.96")
fs=fs.replace('aperture_top=top+3',"op=1-float(c.get('blink',0));aperture_top=185+(top+3-185)*op;bot=185+(bot-185)*op")
fs=fs.replace("ly=187 if closed else top+2", "ly=187 if closed else 185+(top+2-185)*(1-float(c.get('blink',0)))")
exec(fs,A.__dict__);M.face=A.face
clamp=A.clamp;ease=A.ease;ramp=A.ramp;mix=A.mix;pulse=A.pulse
INK='#332f30'
# Shot ranges are provisional scene-level edit choices informed by overlapping ASR evidence,
# not falsely certified sentence/word timings. Source audio itself is never stretched.
SHOTS=[
 (0,4.33,'kitchen','hook'),(4.33,11.15,'kitchen','wash'),
 (11.15,20.85,'insert','crack'),(20.85,25.35,'kitchen','shelf'),
 (25.35,33.3,'kitchen','remember'),(33.3,41.05,'kitchen','pickup'),
 (41.05,45.35,'veranda','mother-question'),(45.35,53.5,'kitchen','refusal'),
 (53.5,59.8,'veranda','silence'),(59.8,71.55,'veranda','care'),
 (71.55,79.3,'kitchen','after-call'),(79.3,86.95,'kitchen','conflicted'),
 (86.95,98.4,'grocery','father'),(98.4,105.85,'homestead','return'),
 (105.85,111.65,'gifts','food'),(111.65,120,'childhood','question')]
BASE={}
def remove_objects(rt,names):
 for par in list(rt.iter()):
  for ch in list(par):
   if ch.get('data-object') in names:par.remove(ch)

def prepare():
 paths={'kitchen':'E01-kitchen','veranda':'E04-veranda','grocery':'E06-grocery','homestead':'E03-homestead','childhood':'E05-childhood-room'}
 for n,f in paths.items():
  rt=ET.parse(ROOT/'approvals/environment_redesign_v3/backgrounds'/f'{f}.svg').getroot()
  # No duplicate old cup while it is held/washed; displayed later in the same kitchen.
  if n in ('kitchen','veranda'):remove_objects(rt,{'P01-cracked-memory-cup'})
  s=ET.tostring(rt)
  BASE[n]=Image.open(BytesIO(cairosvg.svg2png(bytestring=s))).convert('RGB')
  BASE[n].save(O/'cache'/f'{n}.png')

def blinklevel(t,seed=0):
 # Deterministic irregular 3.1–6.2 s intervals, 170–210 ms lids, occasional double blink.
 rng=np.random.default_rng(409+seed);at=.85+seed*.37;centres=[]
 while at<125:
  centres.append(at)
  if rng.random()<.13:centres.append(at+.32)
  at+=float(rng.uniform(3.1,6.2))
 z=0.
 for c in centres:
  dt=t-c
  if -.085<=dt<=.105:
   z=max(z,ease((dt+.085)/.085) if dt<0 else 1-ease(dt/.105))
 return z

def world(local,x,g,k,n='mitu',lean=0,dy=0):
 a=local
 if M.C[n].get('child'):a=(33+.85*a[0],76.2+.7*a[1]);G=474.5
 else:G=569
 a=A.rot(a,lean,(220,390 if M.C[n].get('child') else 430))
 return x+(a[0]-220)*k,g+(a[1]+dy-G)*k

def contact_shadow(n,x,g,k,feet=None):
 # Two local contact shapes, no broad floating oval. Coordinates follow each sole,
 # with lower opacity/width during swing; root/head breathing never moves the ground.
 f='';feet=feet or [(199,561),(241,561)]
 for j,ft in enumerate(feet):
  xx,yy=world(ft,x,g,k,n);lift=max(0,561-ft[1])*k
  sy=g-2.7*k if not M.C[n].get('child') else g-1.8*k
  f+=f'<ellipse cx="{xx:.3f}" cy="{sy:.3f}" rx="{(18 if not M.C[n].get("child") else 14)*k*(1-min(.35,lift/85)):.3f}" ry="{3.1*k:.3f}" fill="#574734" fill-opacity="{.17*(1-min(.8,lift/30)):.3f}" stroke="none"/>'
 return f

def actor(n,t,x,g=995,k=1.23,po=None,emotion='neutral',lean=0,nod=0,dy=0,look=0,view='front',feet=None,seed=0,shadow=True):
 M.CURRENT=M.C[n] # Footwear helper lives in models: correct per-character skin, not stale previous actor.
 s=contact_shadow(n,x,g,k,feet) if shadow else ''
 s+=A.actor(n,t,x,ground=g,scale=k,poses=po,emotion=emotion,lean=lean,nod=nod,bodydy=dy,look=look,view=view,feet=feet,isblink=blinklevel(t,seed),ident='test'+str(seed))
 return s

def target_pose(n,targets,x,g,k,po=None,dy=0,lean=0):
 po=deepcopy(po or A.POSES['rest'])
 for j,wx,wy in targets:
  w=A.inv_hand(n,wx,wy,x,ground=g,scale=k,lean=lean,bodydy=dy)
  a=(166 if j==0 else 276,280)
  # A gently rounded elbow bowed outward, never an angular elbow construction.
  elbow=((a[0]+w[0])*.5+(-25 if j==0 else 25),(a[1]+w[1])*.5+38)
  po[j]=(elbow,w,'hold',0)
 return po

def phone(x,y,k=1,ang=0):
 return f'<g transform="translate({x} {y}) rotate({ang}) scale({k})">'+E.rect(-12,-28,24,56,'#394c4c',5,INK,2.5)+E.rect(-8,-20,16,35,'#759c94',2,'none')+E.line(-4,-24,4,-24,'#a8b7a8',2)+E.ell(0,22,2,2,'#b7b9a3','none')+'</g>'

def phone_actor(n,t,x,g,k,po,**kwargs):
 # The visible phone is parented to the hand, not independently tweened.
 s=actor(n,t,x,g,k,po,**kwargs)
 w=po[0][1];wx,wy=world(w,x,g,k,n,kwargs.get('lean',0),kwargs.get('dy',0))
 s+=phone(wx-5*k,wy-6*k,k,kwargs.get('nod',0)*.08)
 s+=E.ell(wx+7*k,wy+3*k,3.7*k,7*k,M.C[n]['skin'],INK,1.6)
 return s

def pack(x,y,k=.8):
 s=E.path('M-35-35Q0-27 35-35L42 27Q0 41-42 27Z','#bc9a60')+E.path('M-17-34Q-22-79 0-79Q22-79 17-34','none',INK,3)
 return E.group(s,x,y,k)

def svg_layer(f):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><g stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{f}</g></svg>'

def scene(t):
 idx=next(i for i,(a,b,_,_) in enumerate(SHOTS) if a<=t<b);a,b,bgname,act=SHOTS[idx];u=t-a;dur=b-a
 f='';camera=(960,540,1.0)
 if bgname=='insert':
  im=Image.new('RGB',(W,H),'#e0ce9e')
  f+=E.rect(0,690,1920,390,'#5f8a83',0,'none')+E.path('M0 699Q960 656 1920 699','none','#adc4ad',5)
  # Supporting forearms enter from the lower frame, with consistent sleeve/bangle/palm.
  f+=E.path('M340 1080Q492 825 786 692','none',INK,65)+E.path('M340 1080Q492 825 786 692','none','#2e6f5e',58)
  f+=E.ell(799,679,27,28,M.C['mitu']['skin'],INK,3)+E.ell(767,698,8,29,'#c9a65d',INK,2)
  f+=E.cup(924,708,4.9,crack=True)
  # Wiping cloth moves only at the rim, not across the identifying crack.
  q=(math.sin(u*1.8)+1)/2;wx=1022+37*q;wy=542+8*math.sin(u*1.8)
  f+=E.path(f'M1540 1080Q1400 728 {wx+57} {wy+27}','none',INK,64)+E.path(f'M1540 1080Q1400 728 {wx+57} {wy+27}','none','#2e6f5e',57)
  f+=E.ell(wx+43,wy+17,42,27,M.C['mitu']['skin'],INK,3)+E.rect(wx-34,wy-6,102,43,'#e9ddba',10,INK,3)
  f+=E.path(f'M{wx-12} {wy+2}q17 12 8 28M{wx+24} {wy+2}q-6 15 6 29','none','#baa883',2)
  camera=(950,645,1.04+.018*ramp(u,0,dur))
 elif bgname=='gifts':
  im=BASE['homestead'].copy()
  # An original paper packet/tray insert avoids multiplying the hero cup or introducing tea into it.
  f+=E.path('M0 1080L150 733H1770L1920 1080Z','#9e7447')+E.ell(985,790,544,129,'#a6b8ad',INK,4)+E.ell(985,778,509,102,'#dfd6b4',INK,3)
  kind=0 if u<2.3 else (1 if u<4.2 else 2)
  if kind==0:
   for j in range(4):
    xx=710+j*166;yy=770+(j%2)*30
    for rx in [53,37,22]:f+=E.ell(xx,yy,rx,rx*.56,'none','#bd7029',12)
    f+=E.path(f'M{xx-38} {yy+6}q33-35 73-6','none','#e0a337',8)
  elif kind==1:
   for xx,yy in [(760,781),(936,741),(1093,795),(1234,742)]:f+=E.ell(xx,yy,68,64,'#d18a31',INK,3)+E.ell(xx-19,yy-27,11,7,'#e4a748','none')+E.path(f'M{xx-5} {yy-61}q14-31 33-15q-6 23-33 15Z','#517847')
  else:
   for j in range(3):f+=E.group(E.rect(-106,-43,212,86,'#a35444',5,INK,3)+E.path('M-63-43V43M63-43V43','none','#d5af62',3)+E.rect(-52,-29,104,58,'#e8c789',3,INK,2),760+j*239,776,1)
  camera=(960,700,1.02)
 else:
  im=BASE[bgname].copy()
  if act in ['hook','wash']:
   x,g,k=1182,998,1.24;cx,cy=1203,680
   wx=cx+23+9*math.sin(t*2.05);wy=cy-36+4*math.sin(t*2.05)
   po=target_pose('mitu',[(0,cx-27,cy-13),(1,wx,wy)],x,g,k)
   f+=actor('mitu',t,x,g,k,po,emotion='sad' if act=='hook' else 'thinking',nod=3.1,dy=.9*math.sin(t*1.4),look=-.7,seed=1)
   f+=E.cup(cx,cy,1.04,crack=True)+E.rect(wx-20,wy-9,36,21,'#e6dcc1',6,INK,1.6)
   if act=='wash':
    f+=E.path('M1281 620Q1280 643 1259 650','none','#a9cdca',3)
   camera=(1170,650,1.36+.025*ramp(u,0,dur)) if act=='hook' else (1180,634,1.26)
  elif act=='shelf':
   # Continuous match-action insert. Wrist stays attached to sleeve entering outside frame.
   q=ramp(u,.25,3.0);rel=ramp(u,3.05,3.7)
   cx=mix(852,724,q);cy=mix(510,292,q)-18*math.sin(q*math.pi)
   hx=cx+28+55*rel;hy=cy-11+65*rel
   f+=E.path(f'M1240 1080Q{hx+166} {hy+240} {hx} {hy}','none',INK,31)+E.path(f'M1240 1080Q{hx+166} {hy+240} {hx} {hy}','none','#2e6f5e',25)
   f+=E.ell(hx,hy,13,10,M.C['mitu']['skin'],INK,2)+E.ell(hx+21,hy+33,6,13,'#c9a65d',INK,1.5)
   f+=E.cup(cx,cy,.88,crack=True)
   camera=(788,483,1.93)
  elif act=='remember':
   f+=E.cup(724,292,.88,crack=True)
   po=A.posekeys(u,[(0,'rest'),(1.1,'heart'),(3.7,'heart'),(5.8,'rest'),(9,'rest')])
   f+=actor('mitu',t,1000,1000,1.3,po,emotion='held_tears',nod=-5*ramp(u,.4,3),lean=-1.8*ramp(u,1,3),dy=1.1*math.sin(t*1.1),look=-2,seed=1)
   camera=(986,640,1.43+.035*ramp(u,0,dur))
  elif act in ['pickup','refusal']:
   f+=E.cup(724,292,.88,crack=True)
   x,g,k=1100,1000,1.29
   rest=deepcopy(A.POSES['rest']);ear=deepcopy(A.POSES['rest']);ear[0]=((132,302),(143,210),'hold',-8)
   if act=='pickup':
    q=ramp(u,2.7,5.05);reach=target_pose('mitu',[(0,1037,682)],x,g,k)
    po=A.blendpose(reach,ear,q);po=A.blendpose(rest,po,ramp(u,1.1,2.1))
    if u<2: f+=phone(1037+1.5*math.sin(u*70),682,k,-90)
    if u<2:f+=actor('mitu',t,x,g,k,po,emotion='worried',nod=-2,look=-2,seed=1)
    else:f+=phone_actor('mitu',t,x,g,k,po,emotion='worried',nod=-2,look=-2,seed=1)
   else:
    po=A.posekeys(u,[(0,'rest'),(1,'rest'),(2.9,'open'),(5,'open'),(7,'heart'),(9,'heart')]);po[0]=ear[0]
    f+=phone_actor('mitu',t,x,g,k,po,emotion='guilty' if u>2.6 else 'sad',nod=4*pulse(u,1.7,3.4,5.4),look=2.1,view='threequarter',seed=1)
   camera=(1095,635,1.35+.035*ramp(u,0,dur))
  elif bgname=='veranda':
   x,g,k=1380,1000,1.17;ear=deepcopy(A.POSES['rest']);ear[0]=((132,303),(143,210),'hold',-8)
   if act=='mother-question':
    po=A.posekeys(u,[(0,'heart'),(1.2,'open'),(3.6,'heart'),(5,'heart')]);em='pleading';nod=-2
   elif act=='silence':
    po=A.posekeys(u,[(0,'heart'),(1.8,'rest'),(6,'rest')]);em='held_tears';nod=5*ramp(u,.3,3.4)
   else:
    po=A.posekeys(u,[(0,'rest'),(1.5,'open'),(3.6,'heart'),(5.9,'point'),(7.6,'heart'),(10,'rest'),(13,'rest')]);em='affection' if u>1 else 'sad';nod=2.8*pulse(u,1,2,3)+3*pulse(u,8,9,10)
   po[0]=ear[0]
   f+=phone_actor('amena',t,x,g,k,po,emotion=em,nod=nod,dy=1.0*math.sin(t*1.2),look=-1.5,seed=2)
   camera=(1285,645,1.40+.045*ramp(u,0,dur))
  elif act in ['after-call','conflicted']:
   f+=E.cup(724,292,.88,crack=True)
   x,g,k=1100,1000,1.29
   if act=='after-call':
    ear=deepcopy(A.POSES['rest']);ear[0]=((132,302),(143,210),'hold',0)
    po=A.posekeys(u,[(0,'rest'),(2,'rest'),(3.8,'heart'),(7.8,'heart')]);po=A.blendpose(ear,po,ramp(u,.3,2.1))
    f+=phone_actor('mitu',t,x,g,k,po,emotion='hurt' if u<4.4 else 'annoyed',lean=-2.4*ramp(u,2.5,5.5),nod=5*ramp(u,2.5,5.3),dy=1.2*math.sin(t*1.1),look=-1.6,seed=1)
   else:
    po=A.posekeys(u,[(0,'cross'),(1,'cross'),(3.2,'open'),(4.8,'heart'),(7.7,'heart')])
    f+=actor('mitu',t,x,g,k,po,emotion='guilty' if u>2.7 else 'annoyed',lean=mix(-2.2,1.3,ramp(u,1,5)),nod=5*ramp(u,2,5),dy=1.2*math.sin(t*1.1),look=-2,seed=1)
   camera=(1090,635,1.43+.045*ramp(u,0,dur))
  elif act=='father':
   # Counter is real foreground occlusion, so legs and hands cannot draw across its face.
   rt=ET.parse(ROOT/'approvals/environment_redesign_v3/backgrounds/E06-grocery.svg').getroot()
   fg=next(ch for ch in rt if ch.get('id')=='foreground')
   po=A.posekeys(u,[(0,'rest'),(1.9,'open'),(3.5,'rest'),(6.7,'heart'),(9,'rest'),(12,'rest')])
   f+=actor('anwar',t,953,1010,1.19,po,emotion='smile' if u<5.5 else 'affection',nod=2*pulse(u,2,3.5,5),dy=1*math.sin(t),seed=3,shadow=False)
   f+=ET.tostring(fg,encoding='unicode')
   camera=(942,579,1.14+.035*ramp(u,0,dur))
  elif act=='return':
   root=lambda z:mix(1210,1112,ramp(z,.7,5.2));x=root(u);g=978;k=1.05
   feet=A.footcycle('anwar',u,root,k,(.7,5.2));moving=ramp(u,.5,.9)*(1-ramp(u,4.9,5.5))
   po=deepcopy(A.POSES['rest']);swing=math.sin(u*2*math.pi/.86)*10*moving
   po[0]=((155,360),(170,422),'hold',0);po[1]=((293+swing*.4,355),(282+swing,430),'rest',0)
   f+=actor('anwar',t,x,g,k,po,emotion='affection',feet=feet,nod=-2,dy=1.3*abs(math.sin(u*7))*moving,seed=3)
   wx,wy=world(po[0][1],x,g,k,'anwar');f+=pack(wx,wy+58,.76)
   # Child watches the homecoming; different blink timing, tiny anticipation, no shared idle loop.
   po2=A.posekeys(u,[(0,'rest'),(2.4,'heart'),(4.1,'open'),(7.5,'open')])
   f+=actor('mitu_child',t,719,1000,.99,po2,emotion='smile',nod=-3*pulse(u,3,4.2,5.8),look=2,seed=4)
   camera=(981,675,1.14+.018*ramp(u,0,dur))
  elif act=='question':
   # All ages retain their audited designs; the narrator is not lip-synced as a character.
   f+=actor('anwar',t,1185,1000,1.12,A.POSES['rest'],emotion='affection',nod=3*pulse(u,3.6,5.2,7.8),look=-2,seed=3)
   f+=actor('mitu_child',t,640,1004,1.02,A.posekeys(u,[(0,'heart'),(3,'rest'),(7,'rest'),(9,'rest')]),emotion='smile',look=2,seed=4)
   po=A.posekeys(u,[(0,'cross'),(1,'cross'),(3,'open'),(4.4,'point'),(5.8,'open'),(8.5,'open')])
   f+=actor('rakib_child',t,902,1008,1.03,po,emotion='annoyed' if u<3.4 else 'confused',lean=-2*pulse(u,2,3.8,6.4),nod=-5*pulse(u,1,2.7,4.6),look=2,seed=5)
   camera=(951,683,1.20+.028*ramp(u,0,dur))
 layer=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg_layer(f).encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 # Camera acts on set + cast + shadows together: no sliding overlay or screen-fixed shadow.
 cx,cy,z=camera;cw=W/z;ch=H/z;cx=max(cw/2,min(W-cw/2,cx));cy=max(ch/2,min(H-ch/2,cy))
 im=im.transform((W,H),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
 return im,svg_layer(f),idx

def audio():
 sr=24000
 with wave.open(str(ROOT/'inputs/narration.wav'),'rb') as w:
  assert w.getnchannels()==1 and w.getsampwidth()==2 and w.getframerate()==sr
  raw=w.readframes(sr*DURATION);dry=np.frombuffer(raw,dtype='<i2').astype(np.float64)/32768
 gain=min(1.8,.84/max(abs(dry)));voice=dry*gain;sfx=np.zeros_like(voice);rng=np.random.default_rng(154)
 events=[]
 def put(at,sig,label):
  start=round(at*sr);N=min(len(sig),len(sfx)-start)
  if N<1:return
  sfx[start:start+N]+=sig[:N];events.append({'time':at,'duration':N/sr,'sound':label})
 def tap(at,amp=.009,freq=630,dur=.17,label='ceramic touch'):
  tt=np.arange(int(sr*dur))/sr;env=(1-np.exp(-tt*1400))*np.exp(-tt*35)
  sig=amp*env*(np.sin(2*np.pi*freq*tt)+.22*np.sin(2*np.pi*freq*2.71*tt))
  put(at,sig,label)
 for at in [24.2]:tap(at,.007,880,.18,'old cup set gently on shelf')
 for at in [33.65,34.37]:
  tt=np.arange(int(sr*.28))/sr;put(at,.004*np.sin(2*np.pi*112*tt)*np.sin(np.pi*np.arange(len(tt))/len(tt))**2,'muted phone vibration')
 # Very low, band-smoothed washing sound; no continuous music bed or attention-grabbing chimes.
 N=int(sr*6.2);nn=rng.standard_normal(N);smooth=np.convolve(nn,np.ones(9)/9,mode='same');env=np.minimum(1,np.arange(N)/(sr*.4))*np.minimum(1,(N-np.arange(N))/(sr*.5))
 put(4.55,smooth*.0035*env,'quiet water/cloth wash')
 for at in [99.4,99.83,100.26,100.69,101.12,101.55,101.98,102.41,102.84,103.27]:tap(at,.004,105,.16,'soft earth foot contact')
 # Narration-dependent gentle upper limit: SFX stays at least 20 dB lower in active speech windows.
 block=2400
 for st in range(0,len(sfx),block):
  en=min(len(sfx),st+block);v=np.sqrt(np.mean(voice[st:en]**2));q=np.sqrt(np.mean(sfx[st:en]**2));cap=max(.00035,v*.095)
  if q>cap:sfx[st:en]*=cap/q
 mixaudio=voice+sfx;assert max(abs(mixaudio))<.96
 def save(name,x):
  with wave.open(str(O/name),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
 save('narration_and_low_sfx.wav',mixaudio);save('low_sfx_only.wav',sfx)
 def db(x):return float(20*np.log10(max(1e-12,np.sqrt(np.mean(x*x)))))
 data={'source':'inputs/narration.wav','source_first_120s_sha256':hashlib.sha256(raw).hexdigest(),'duration':DURATION,'narration_gain_db':float(20*np.log10(gain)),'voice_rms_dbfs':db(voice),'sfx_rms_dbfs':db(sfx),'mix_peak_dbfs':float(20*np.log10(max(abs(mixaudio)))),'speech_stretched_or_regenerated':False,'music':False,'events':events}
 (O/'audio_mix_report.json').write_text(json.dumps(data,indent=2));return data

STILLS=[.8,6.5,14.7,22.1,24.7,29,35,39.4,43,49,56.2,64,70,75.8,83.3,90.5,97,101.5,107,109,111,114,118.5]
def stills():
 for t in STILLS:
  im,s,i=scene(t);im.save(O/'stills'/f'{t:06.2f}s.jpg',quality=94);(O/'source_frames'/f'{t:06.2f}s.svg').write_text(s)
 contact=Image.new('RGB',(1920,math.ceil(len(STILLS)/3)*390),'#f7e7c4');d=ImageDraw.Draw(contact);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
 for j,t in enumerate(STILLS):
  im=Image.open(O/'stills'/f'{t:06.2f}s.jpg');im.thumbnail((640,360));x=j%3*640;y=j//3*390;contact.paste(im,(x,y));d.text((x+12,y+364),f'{t:.2f}s',fill=INK,font=font)
 contact.save(O/'Test_Clip_Contact_Sheet.jpg',quality=93)

def render():
 audio();stills();video=O/'silent_1080p.mp4'
 cmd=[FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',str(video)]
 log=open(O/'encoder.log','w');p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=log,stderr=log);st=time.time()
 for i in range(FPS*DURATION):
  im,s,si=scene(i/FPS);p.stdin.write(im.tobytes())
  if i%120==0:print(f'{i}/2880 frames | {time.time()-st:.1f}s | shot {si+1}',flush=True)
 p.stdin.close();rc=p.wait();log.close();assert rc==0,(O/'encoder.log').read_text()[-2000:]
 final=O/'Maa_2min_Narration_Acting_Test_V1_1080p.mp4'
 subprocess.run([FF,'-y','-i',str(video),'-i',str(O/'narration_and_low_sfx.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t','120','-movflags','+faststart',str(final)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'mux.log','w'))
 print('DONE',final,final.stat().st_size,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stills',action='store_true');p.add_argument('--render',action='store_true');a=p.parse_args();prepare()
 (O/'shot_plan.json').write_text(json.dumps({'status':'test scene-level timings; not listening-verified word alignment','fps':24,'duration':120,'lip_sync':'none: supplied narrator retained, expression only','shots':[{'start':a,'end':b,'set':c,'action':d} for a,b,c,d in SHOTS]},indent=2))
 if a.render:render()
 else:stills();print(audio())
