"""Late-film shared staging: pinned V4 art, grounded contacts, no narration mouths."""
from pathlib import Path
from io import BytesIO
from copy import deepcopy
import math,xml.etree.ElementTree as ET
from PIL import Image
import film_dialogue_runtime as F
import build_environment_redesign_v3 as V
T,A,M,E=F.T,F.A,F.M,F.E
SEEDS={'mitu':1,'amena':2,'karim':9,'piu':7,'rakib':6}

def backgrounds(shots,remove=None):
 result={}
 for code in {s[2] for s in shots}:
  rt=ET.parse(next((T.ROOT/'approvals/environment_redesign_v3/backgrounds').glob(code+'-*.svg'))).getroot()
  T.remove_objects(rt,set((remove or {}).get(code,[])))
  result[code]=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=ET.tostring(rt)))).convert('RGB')
 return result

class Stage:
 def __init__(self,t,bg,extra=()):self.t=t;self.im=bg.copy();self.f='';self.cast=[];self.camera=(960,540,1);self.extra=list(extra);self.contacts=[]
 def actor(self,n,x,g=1000,k=1.08,po=None,em='thinking',blue=False,**kw):
  seed=SEEDS.get(n,13);t=self.t;breath=.92*math.sin(t*(1.18+seed*.019)+seed*.79)
  po=deepcopy(po or A.POSES['rest'])
  po=[((el[0],el[1]-breath*.55),(wr[0],wr[1]-breath),kind,ang) for el,wr,kind,ang in po]
  kw['dy']=kw.get('dy',0)+breath
  s,m=F.render_actor(n,t,x,g,k,po,emotion_name=em,seed=seed,**kw)
  if blue:s=s.replace('#657653','#527f9b').replace('#48563e','#35556f').replace('#344633','#314858')
  self.f+=s;self.cast.append(m)
 def reach(self,n,x,g,k,targets,base=None):
  self.contacts += [{'actor':n,'wrist':j,'world':[wx,wy]} for j,wx,wy in targets]
  return T.target_pose(n,targets,x,g,k,base or A.POSES['rest'])
 def phone(self,n,x,g=1000,k=1.08,em='worried',po=None,blue=False,**kw):
  po=deepcopy(po or A.POSES['rest']);po[0]=((132,302),(143,210),'hold',-8)
  self.actor(n,x,g,k,po,em,blue=blue,**kw)
  wx,wy=T.world(po[0][1],x,g,k,n,kw.get('lean',0),kw.get('dy',0));self.f+=T.phone(wx-5*k,wy-6*k,k)
 def walk(self,n,x0,x1,u,dur,g=1000,k=1.08,em='thinking',blue=False,**kw):
  root=lambda z:A.mix(x0,x1,A.ramp(z,.35,dur-.35));x=root(u)
  self.actor(n,x,g,k,A.POSES['rest'],em,feet=A.footcycle(n,u,root,k,(.35,dur-.35)),blue=blue,look=2 if x1>x0 else -2,**kw)
  return x
 def steam(self,x,y,amount=.16):
  for j in range(2):
   q=(self.t*.31+j*.5)%1;self.f+=E.path(f'M{x+4*math.sin(self.t+j)} {y-34-q*25}q-7-13 0-22','none','#f4e9cf',2).replace('/>',f' opacity="{amount*math.sin(q*math.pi)}"/>')
 def finish(self,checks,act,save=None):
  # Restrained window dust, secondary to independent full-body breathing/acting.
  for j in range(6):
   x=320+(j*173%1120)+7*math.sin(self.t*.27+j);y=340+((j*83+self.t*(5+j%3))%480)
   self.f+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.4" fill="#ffe2a8" opacity=".13" stroke="none"/>'
  bub,check=F.bubble(self.t,self.cast,self.camera,self.extra)
  if check:checks.append(dict(time=round(self.t,4),shot=act,**check));assert check['speaker_visible'],check
  active=F.active(self.t);talking=[c['name'] for c in self.cast if c['talking']]
  assert talking==([active['speaker']] if active else []),(self.t,act,talking,active and active['speaker'])
  s=T.svg_layer(self.f+bub);layer=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA');self.im.paste(layer,(0,0),layer)
  cx,cy,z=self.camera;cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy))
  self.im=self.im.transform((1920,1080),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
  if save:Path(save).write_text(s)
  return self.im,act

def doll(x,y,k=.8):
 return E.group(E.ell(0,-39,17,19,'#d4a079')+E.path('M-15-22Q0-31 15-22L24 17H-24Z','#bb656e')+E.path('M-13-18L-33-1M13-18L33-1','none',T.INK,7)+E.path('M-10 17L-10 32M10 17L10 32','none',T.INK,8)+E.ell(-6,-41,2,2,T.INK)+E.ell(6,-41,2,2,T.INK)+E.path('M-5-32Q0-28 5-32','none',T.INK,2),x,y,k)

def food(x,y,k=1):
 return E.group(E.path('M-72-26L58-26L75 10H-85Z','#d4ba83')+E.ell(-8,-24,66,17,'#e6d9b9')+''.join(E.ell(-48+j*27,-26,14,8,'#bf8a43',T.INK,1.5) for j in range(4)),x,y,k)

def bag(x,y,k=.8):
 return E.group(E.path('M-30-42Q-35-91 0-90Q34-91 30-42','none','#746744',5)+E.path('M-47-44H47L55 35Q0 51-55 35Z','#c4ac70'),x,y,k)

def main(module):
 import argparse
 import film_sequence_io as IO
 p=argparse.ArgumentParser();p.add_argument('--render',action='store_true');args=p.parse_args();module.prepare()
 IO.movie(module) if args.render else IO.stills(module)
