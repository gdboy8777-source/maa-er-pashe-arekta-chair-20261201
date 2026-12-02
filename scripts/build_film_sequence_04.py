"""Film sequence 04, Karim/Anwar's separate places and Shiuli's equal fear."""
from pathlib import Path
from io import BytesIO
from copy import deepcopy
import sys,math,json,argparse,xml.etree.ElementTree as ET
from PIL import Image
import film_dialogue_runtime as F
import film_sequence_io as IO
T,A,M,E=F.T,F.A,F.M,F.E;R=T.ROOT;SEQUENCE='04';FRAMES=(10331,13634);OUTPUT_NAME='Sequence_04_430_to_568s_1080p.mp4'
O=R/'production/full_film_v1/sequence_04';O.mkdir(exist_ok=True,parents=True)
for d in ['stills','source_frames']:(O/d).mkdir(exist_ok=True)
SHOTS=[(10331/24,440,'E04','meeting-karim'),(440,450.2,'E04','respectful-greeting'),(450.2,457.5,'E04','mother-gives-space'),(457.5,469.2,'E04','karim-companion'),(469.2,479.65,'E04','glasses-on-head-memory'),(479.65,484.6,'E04','father-boundary'),(484.6,498,'E04','veranda-corner'),(498,504.05,'E04','not-yet-accepting'),(504.05,514,'E15','shiuli-meeting'),(514,517.65,'E15','shared-question'),(517.65,532.3,'E16','machine-memory'),(532.3,547.49,'E16','fear-of-removal'),(547.49,552.6,'insert','remember-cracked-cup'),(552.6,561,'E15','hands-and-promise'),(561,13634/24,'E15','equal-fear')]
BG={};CHECKS=[]
def prepare():
 for code in {s[2] for s in SHOTS if s[2]!='insert'}:
  p=next((R/'approvals/environment_redesign_v3/backgrounds').glob(code+'-*.svg'));rt=ET.parse(p).getroot()
  if code=='E04':T.remove_objects(rt,{'P01-cracked-memory-cup'})
  BG[code]=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=ET.tostring(rt)))).convert('RGB')
def render(t,save=False):
 i=next(i for i,s in enumerate(SHOTS) if s[0]<=t<s[1]);a,b,code,act=SHOTS[i];u=t-a;dur=b-a;im=BG[code].copy() if code!='insert' else Image.new('RGB',(1920,1080),'#dec99c');f='';cast=[];camera=(960,540,1);extra=[]
 def actor(n,x,g=1000,k=1.1,po=None,em='neutral',**kw):
  nonlocal f
  seed={'mitu':1,'amena':2,'karim':9,'shiuli':10}.get(n,11)
  # Independent sub-pixel breathing keeps a listening character alive without moving planted soles.
  # Counter-transform elbow/wrist controls: held hands and machine-edge contact stay in world space.
  breath=.82*math.sin(t*(1.15+seed*.017)+seed*.79)
  po=deepcopy(po or A.POSES['rest'])
  po=[((el[0],el[1]-breath*.55),(wr[0],wr[1]-breath),kind,ang) for el,wr,kind,ang in po]
  kw['dy']=kw.get('dy',0)+breath
  if act=='equal-fear':
   nodbeat=A.pulse(u,.4,1.7,3.5) if n=='mitu' else A.pulse(u,3.1,4.4,6.2)
   kw['nod']=kw.get('nod',0)+1.7*nodbeat
  s,m=F.render_actor(n,t,x,g,k,po,emotion_name=em,seed=seed,**kw);f+=s;cast.append(m)
 if code=='E04':
  extra=[[1138,310,1275,442]];kx,kg,kk=1255,1055,1.10;dx,dg,dk=828,1000,1.1
  if act=='meeting-karim':
   root=lambda z:A.mix(490,828,A.ramp(z,.4,6.9));dx=root(u);feet=A.footcycle('mitu',u,root,dk,(.4,6.9));actor('mitu',dx,dg,dk,A.POSES['rest'],'thinking',feet=feet,look=2,nod=3)
   actor('karim',kx,kg,kk,A.POSES['rest'],'shy',seated=True,look=-2,nod=3)
  else:
   if act=='respectful-greeting':
    kp=A.posekeys(u,[(0,'rest'),(2,'think'),(4.5,'rest'),(6.9,'open'),(dur,'rest')]);ke='shy';dp=A.POSES['rest'];de='thinking'
   elif act=='mother-gives-space':kp=A.POSES['rest'];ke='awkward';dp=A.posekeys(u,[(0,'apology'),(2,'rest'),(dur,'rest')]);de='thinking'
   elif act=='karim-companion':kp=A.posekeys(u,[(0,'rest'),(2,'heart'),(5,'open'),(8.5,'heart'),(dur,'rest')]);ke='affection';dp=A.POSES['rest'];de='hurt'
   elif act=='glasses-on-head-memory':
    q=A.pulse(u,.2,1.7,4.2);touch=T.target_pose('karim',[(1,1323,577)],kx,kg,kk,A.POSES['rest']);kp=A.blendpose(A.POSES['rest'],touch,q);ke='shy';dp=A.POSES['rest'];de='thinking'
   elif act=='father-boundary':kp=A.POSES['rest'];ke='hurt';dp=A.posekeys(u,[(0,'heart'),(.9,'open'),(2.4,'heart'),(dur,'heart')]);de='determined'
   elif act=='veranda-corner':kp=A.posekeys(u,[(0,'rest'),(1.4,'open'),(4.6,'heart'),(7.4,'open'),(10,'rest'),(dur,'rest')]);ke='affection';dp=A.POSES['heart'];de='hurt'
   else:kp=A.POSES['rest'];ke='affection';dp=A.POSES['cross'];de='guilty'
   actor('karim',kx,kg,kk,kp,ke,seated=True,look=-2,nod=2*A.pulse(u,1,2.2,3.8))
   actor('mitu',dx,dg,dk,dp,de,look=2,nod=3)
   if act=='mother-gives-space':
    x=A.mix(1510,1850,A.ramp(u,.3,5.8));feet=A.footcycle('amena',u,lambda z:A.mix(1510,1850,A.ramp(z,.3,5.8)),.93,(.3,5.8));actor('amena',x,970,.93,A.POSES['rest'],'thinking',feet=feet,look=2)
 elif code=='E15':
  dx,sx=882,1245
  if act=='shiuli-meeting':
   q=A.ramp(u,.4,3.1);sx=A.mix(1430,1245,q);targetx=1085;targety=793
   sp=T.target_pose('shiuli',[(0,targetx,targety)],sx,1000,1.09,A.POSES['rest']);sp=A.blendpose(A.POSES['rest'],sp,q)
   dp=T.target_pose('mitu',[(1,targetx+12,targety)],dx,1000,1.1,A.POSES['rest']);dp=A.blendpose(A.POSES['rest'],dp,q);se='worried';de='surprise'
  elif act=='shared-question':sp=A.POSES['heart'];dp=A.POSES['open'];se='hurt';de='surprise'
  else:
   # Hands meet at one world-space contact anchor; neither wrist floats separately.
   q=A.ramp(u,.3,2.4) if act=='hands-and-promise' else 1;hx,hy=1088,797
   dp=T.target_pose('mitu',[(1,hx,hy)],dx,1000,1.1,A.POSES['rest']);sp=T.target_pose('shiuli',[(0,hx+10,hy+2)],sx,1000,1.09,A.POSES['rest']);dp=A.blendpose(A.POSES['rest'],dp,q);sp=A.blendpose(A.POSES['rest'],sp,q);de='touched';se='held_tears'
  actor('mitu',dx,1000,1.1,dp,de,look=2,nod=3)
  actor('shiuli',sx,1000,1.09,sp,se,look=-2,nod=3)
 elif code=='E16':
  sx=1510;targetx,targety=1340,690
  touch=T.target_pose('shiuli',[(0,targetx,targety)],sx,1000,1.09,A.POSES['rest']);q=A.ramp(u,.4,2.4) if act=='machine-memory' else 1-A.ramp(u,7.8,11.4);sp=A.blendpose(A.POSES['heart'],touch,q)
  actor('shiuli',sx,1000,1.09,sp,'held_tears' if act=='machine-memory' else 'afraid',look=-2,nod=4)
  actor('mitu',800,1000,1.1,A.POSES['rest'] if u<5 else A.POSES['heart'],'touched',look=2,nod=3)
  # Touch is at the machine base's outer end, never in the needle or moving belt.
 elif act=='remember-cracked-cup':
  f+=E.rect(0,744,1920,336,'#8d6845',0,'none')+E.cup(960,740,4.5,crack=True)
  # A memory insert, not an invented transfer between homes; no steam or new blue cup.
  camera=(960,620,1.02+.075*A.ramp(u,0,dur))
 if code!='insert':
  for j in range(7):
   xx=360+(j*151%1090)+8*math.sin(t*.26+j);yy=390+((j*83+t*(5+j%3))%490);f+=f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="1.5" fill="#ffe2a8" opacity=".17" stroke="none"/>'
 bub,check=F.bubble(t,cast,camera,extra)
 if check:CHECKS.append(dict(time=round(t,4),shot=act,**check));assert check['speaker_visible'],check
 s=T.svg_layer(f+bub);layer=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 cx,cy,z=camera;cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));im=im.transform((1920,1080),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
 if save:(O/'source_frames'/f'{t:08.3f}.svg').write_text(s)
 return im,act
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--render',action='store_true');args=parser.parse_args();prepare();IO.movie(sys.modules[__name__]) if args.render else IO.stills(sys.modules[__name__])
