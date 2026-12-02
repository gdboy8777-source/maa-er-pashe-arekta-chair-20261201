"""Actual next film sequence, original audio 120–252 seconds; internal production pass.
Not another approval proof. Uses shared full-film dialogue/bubble runtime.
"""
from pathlib import Path
from io import BytesIO
from copy import deepcopy
import math,json,subprocess,argparse,xml.etree.ElementTree as ET,time
import numpy as np
from PIL import Image,ImageDraw
import film_dialogue_runtime as F
import film_sequence_io as IO
T,A,M,E=F.T,F.A,F.M,F.E
import build_environment_redesign_v3 as V
R=T.ROOT;O=R/'production/full_film_v1/sequence_02';O.mkdir(exist_ok=True,parents=True)
for d in ['stills','source_frames']:(O/d).mkdir(exist_ok=True)
SHOTS=[(120,127.7,'E05','pocket-promise'),(127.7,133.4,'E05','pocket-discovery'),(133.4,142.1,'E05','child-delight'),(142.1,148.6,'E08','wedding-boarding'),(148.6,161.95,'E08','father-promise'),(161.95,170.4,'E09','hospital-arrival'),(170.4,180.2,'E09','hospital-embrace'),(180.2,193.65,'E09','glasses-dialogue'),(193.65,201.36,'E09','glasses-memory'),(201.36,207.1,'E07','shop-closure'),(207.1,211.25,'E12','rakib-departure'),(211.25,214.8,'E10','own-household'),(214.8,219.5,'E04','mother-alone'),(219.5,225.9,'E04','visits-fade'),(225.9,232.1,'E13','storm-exterior'),(232.1,240.7,'E26','night-question'),(240.7,252,'E14','roof-rain-answer')]
BG={};FG={};CHECKS=[]
def prepare():
 for code in {s[2] for s in SHOTS}:
  p=next((R/'approvals/environment_redesign_v3/backgrounds').glob(code+'-*.svg'));rt=ET.parse(p).getroot()
  # Never duplicate a moving prop, nor imply transfer of the disputed memory cup.
  if code in ['E04','E14']:T.remove_objects(rt,{'P01-cracked-memory-cup'})
  if code=='E08':T.remove_objects(rt,{'cycle-rickshaw-painted-canopy'})
  if code=='E07':
   foreground=next((x for x in rt if x.get('id')=='foreground'),None);FG[code]=ET.tostring(foreground,encoding='unicode') if foreground is not None else ''
  BG[code]=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=ET.tostring(rt)))).convert('RGB')

def glasses(x,y,k=1,open_temple=0):
 s=E.rect(-44,-13,37,27,'none',6,T.INK,3)+E.rect(7,-13,37,27,'none',6,T.INK,3)+E.path('M-7-2Q0-8 7-2','none',T.INK,3)+E.path('M-44-5L-55-22','none',T.INK,3)+E.path(f'M44-5L{55+open_temple*10} {-22+open_temple*20}','none',T.INK,3)
 return E.group(s,x,y,k)
def bag(x,y,k=1,opened=False):
 s=E.path('M-45-33Q0-45 45-33L49 33Q0 47-49 33Z','#826547')+E.path('M-25-31Q-24-78 0-78Q25-78 25-31','none',T.INK,5)
 if opened:s+=E.ell(0,-29,43,8,'#594d3b',T.INK,2)
 return E.group(s,x,y,k)
def chocolate(x,y,k=1,angle=0):
 s=E.rect(-20,-11,40,22,'#8d413d',3,T.INK,2)+E.rect(-12,-9,24,18,'#d2ad64',1,T.INK,1.4)+E.path('M-6-7V7M3-7V7','none','#9d763d',1.4)
 return f'<g transform="translate({x} {y}) rotate({angle}) scale({k})">{s}</g>'
def rain(t,exterior=True):
 s='';count=74 if exterior else 25
 for j in range(count):
  xx=(j*137+t*(44+(j%5)*5))%1980-40;yy=(j*193+t*(420+(j%7)*27))%1190-80
  if not exterior:xx=250+xx*.14;yy=310+(yy%260)
  s+=f'<path d="M{xx:.2f} {yy:.2f}l-7 27" fill="none" stroke="#aec7d0" stroke-width="{1.5+(j%3)*.3}" stroke-opacity=".34"/>'
 if exterior:
  for j in range(9):
   q=(t*.9+j*.13)%1;x=230+j*175
   s+=f'<ellipse cx="{x}" cy="{956+j%3*24}" rx="{3+q*18}" ry="{1+q*3}" fill="none" stroke="#8ca8b3" stroke-width="1.5" opacity="{.32*(1-q)}"/>'
 return s

def render(t,save=False):
 i=next(i for i,s in enumerate(SHOTS) if s[0]<=t<s[1]);a,b,code,act=SHOTS[i];u=t-a;dur=b-a;im=BG[code].copy();f='';cast=[];camera=(960,540,1);extra=[]
 def actor(n,x,g=995,k=1.1,po=None,em='neutral',**kw):
  nonlocal f
  s,m=F.render_actor(n,t,x,g,k,po,emotion_name=em,seed={'mitu':1,'amena':2,'anwar':3,'mitu_child':4,'rakib_child':5,'rakib':6,'piu':7,'mahbub':8}.get(n,9),**kw);f+=s;cast.append(m)
 def phone(n,x,g=995,k=1.1,em='worried',po=None,**kw):
  nonlocal f
  po=deepcopy(po or A.POSES['rest']);po[0]=((132,302),(143,210),'hold',-8);actor(n,x,g,k,po,em,**kw);wx,wy=T.world(po[0][1],x,g,k,n,kw.get('lean',0),kw.get('dy',0));f+=T.phone(wx-5*k,wy-6*k,k)
 if act in ['pocket-promise','pocket-discovery','child-delight']:
  fx,fg,fk=1200,1000,1.12;rx,rg,rk=1055,1008,1.03
  fatherpo=A.posekeys(u,[(0,'rest'),(1.4,'open'),(3.2,'point'),(5.2,'rest'),(dur,'rest')]) if act=='pocket-promise' else deepcopy(A.POSES['rest'])
  actor('anwar',fx,fg,fk,fatherpo,'affection',nod=2.5*A.pulse(u,1,2.5,4.5),look=-2)
  actor('mitu_child',650,1004,1.02,A.posekeys(u,[(0,'heart'),(2.5,'rest'),(dur,'rest')]),'smile',look=2)
  if act=='pocket-promise':
   actor('rakib_child',rx,rg,rk,A.posekeys(u,[(0,'open'),(1.7,'think'),(3.8,'rest'),(dur,'rest')]),'curious',look=2,nod=-3)
  elif act=='pocket-discovery':
   q=A.ramp(u,.5,2.0);release=A.ramp(u,2.5,4.8);cx=A.mix(1224,1109,release);cy=A.mix(744,828,release)
   po=T.target_pose('rakib_child',[(1,cx,cy)],rx,rg,rk,A.POSES['rest']);po=A.blendpose(A.POSES['rest'],po,q)
   actor('rakib_child',rx,rg,rk,po,'curious' if u<2.7 else 'surprise',look=2,nod=-4)
   # One chocolate becomes visible only when it clears the pocket.
   if u>2.35:f+=chocolate(cx,cy,.9,-12*release)
  else:
   jump=A.pulse(u,.35,.95,1.6)*15;po=A.posekeys(u,[(0,'heart'),(.5,'welcome'),(1.8,'heart'),(4,'open'),(dur,'heart')]);po[1]=((299,363),(301,369),'hold',0)
   actor('rakib_child',rx,rg,rk,po,'joy' if .5<u<2 else 'smile',dy=-jump,feet=[(199,561-jump),(241,561-jump)],look=2)
   wx,wy=T.world(po[1][1],rx,rg,rk,'rakib_child',dy=-jump);f+=chocolate(wx,wy,.9,-10)
  camera=(1000,565,1.03)
 elif act in ['wedding-boarding','father-promise']:
  f+=V.rickshaw(800,1010,.88)
  # Tiny original marigold strings are context, not an elaborate invented wedding palace.
  # Rickshaw's original painted floral hood supplies the modest wedding context.
  daughterx=1250;fatherx=1470;g=1002
  po=A.posekeys(u,[(0,'heart'),(2.5,'apology'),(dur,'heart')]);actor('mitu',daughterx,g,1.02,po,'held_tears',nod=6,look=2,lean=1)
  q=A.ramp(u,.6,3.8) if act=='wedding-boarding' else 1
  touch=deepcopy(A.POSES['rest']);touch[0]=(A.inv_hand('anwar',1380,580,fatherx,ground=g,scale=1.15),A.inv_hand('anwar',daughterx+22,528,fatherx,ground=g,scale=1.15),'open',0);po=A.blendpose(A.POSES['rest'],touch,q)
  actor('anwar',fatherx,g,1.15,po,'affection',lean=0,nod=3,look=-2)
  # Hand rests on the top edge of daughter's head; no unsupported floating palm.
  camera=(1260,560,1.04)
 elif act=='hospital-arrival':
  actor('amena',458,963,.94,A.POSES['rest'],'hurt',seated=True,nod=8,look=-1,shadow=False)
  f+=bag(474,815,.76,True)
  root=lambda z:A.mix(1350,772,A.ramp(z,.35,6.9));x=root(u);feet=A.footcycle('mitu',u,root,1.05,(.35,6.9));move=A.ramp(u,.2,.6)*(1-A.ramp(u,6.4,7.2));po=deepcopy(A.POSES['rest']);po[0]=((153,357),(165,431),'hold',0)
  actor('mitu',x,1008,1.05,po,'afraid',feet=feet,lean=-3*move,nod=3,dy=1.4*abs(math.sin(u*7))*move,look=-2)
  wx,wy=T.world(po[0][1],x,1008,1.05,'mitu',lean=-3*move);f+=bag(wx,wy+40,.7)
  camera=(900,545,1.01)
 elif act in ['hospital-embrace','glasses-dialogue','glasses-memory']:
  # Existing bench is at x264–619, seat y800. Seated body/feet map to this actual seat plane.
  mx,mg,mk=458,963,.94
  if act=='hospital-embrace':
   q=A.ramp(u,.2,3.2);x=A.mix(772,664,q)
   ampo=T.target_pose('amena',[(1,652,695)],mx,mg,mk,A.POSES['rest']);ampo=A.blendpose(A.POSES['rest'],ampo,A.ramp(u,4.2,7.7))
   actor('amena',mx,mg,mk,ampo,'hurt',seated=True,nod=8,look=1,shadow=False)
   po=T.target_pose('mitu',[(0,490,694),(1,549,757)],x,1008,1.05,lean=-11*q);po=A.blendpose(A.POSES['rest'],po,q)
   actor('mitu',x,1008,1.05,po,'crying',lean=-11*q,nod=6,dy=.9*math.sin(u*3),look=-2)
   f+=bag(466,815,.76,True)
  else:
   q=A.ramp(u,3.4,6.8) if act=='glasses-dialogue' else 1;gx=A.mix(466,534,q);gy=A.mix(797,736,q)
   ampo=T.target_pose('amena',[(1,gx,gy)],mx,mg,mk,A.POSES['rest']);actor('amena',mx,mg,mk,ampo,'sad',seated=True,nod=7,look=1,shadow=False)
   actor('mitu',721,1008,1.06,A.posekeys(u,[(0,'heart'),(3.8,'apology'),(dur,'apology')]),'held_tears',lean=-6,nod=6,look=-2)
   f+=bag(466,815,.76,True)+glasses(gx,gy,.6,1)
  camera=(671,553,1.10)
 elif act=='shop-closure':
  actor('rakib',1527,1008,1.06,A.POSES['rest'],'sad',nod=5,look=-2)
  f+=bag(1449,945,1)
  # Closed shutter moves only within the real shop opening and behind counter foreground.
  q=A.ramp(u,.5,dur-.5);y=195+q*535
  f+=E.rect(316,195,1116,max(3,y-195),'#788c84',0,T.INK,3)
  for yy in range(205,int(y),25):f+=E.line(322,yy,1425,yy,'#546c66',2)
  f+=E.line(323,y,1425,y,'#3d5a53',7)+FG.get(code,'')
  camera=(960,540,1)
 elif act=='rakib-departure':
  actor('rakib',1030,1000,1.1,A.posekeys(u,[(0,'rest'),(1.6,'think'),(3,'rest'),(dur,'rest')]),'worried',nod=3,look=-2)
  f+=bag(960,935,.9);camera=(1040,560,1.03)
 elif act=='own-household':
  # A simple lunchbox is held by both wrists rather than floating in a generic wave.
  x=1050;cx,cy=1055,757;po=T.target_pose('mitu',[(0,cx-42,cy),(1,cx+42,cy)],x,1000,1.1)
  actor('mitu',x,1000,1.1,po,'thinking',look=-2,nod=4);f+=E.rect(cx-44,cy-17,88,37,'#b1bfaa',8,T.INK,2.5)+E.rect(cx-47,cy-21,94,9,'#5a8b80',4,T.INK,2)
  actor('piu',716,1002,1.02,A.POSES['heart'],'curious',look=2)
  camera=(960,560,1.03)
 elif act in ['mother-alone','visits-fade']:
  actor('amena',1320,1000,1.03,A.posekeys(u,[(0,'rest'),(2,'heart'),(dur,'rest')]),'sad',look=-2,nod=4)
  if act=='visits-fade':
   # First beat is a visit; dissolve visitor across later seasonal beats, never a flashing calendar.
   q=1-A.ramp(u,1.8,3.7);ss,mm=F.render_actor('mitu',t,837,1000,1.06,A.POSES['open'],emotion_name='affection',seed=1,look=2);f+=f'<g opacity="{q}">{ss}</g>'
   if q>.6:cast.append(mm)
   f+=E.path('M255 507Q378 490 485 511L474 525Q357 508 255 520Z','#e1c787','none',0).replace('/>',' opacity=".15"/>')
  camera=(1030,560,1.01)
 elif act=='storm-exterior':
  f+=rain(t,True);camera=(960,540,1)
 elif act=='night-question':
  phone('mitu',1120,1004,1.14,'worried',po=A.POSES['heart'],look=-2,nod=3)
  f+=rain(t,False);camera=(1120,560,1.03)
 elif act=='roof-rain-answer':
  phone('amena',1320,1004,1.10,'affection',po=A.posekeys(u,[(0,'rest'),(2.2,'open'),(5.6,'heart'),(dur,'heart')]),look=-2,nod=3)
  f+=rain(t,False);camera=(1190,560,1.03)
 # Retain restrained animated environmental life without adding texture or boiling linework.
 if code not in ['E13','E14','E26','E09']:
  for j in range(8):
   xx=330+(j*139%1100)+8*math.sin(t*.3+j);yy=390+((j*83+t*(5+j%3))%490)
   f+=f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="1.6" fill="#ffe2a8" opacity=".20" stroke="none"/>'
 bubble,check=F.bubble(t,cast,camera,extra)
 if check:
  CHECKS.append(dict(time=round(t,4),shot=act,**check))
  assert check['speaker_visible'],check
 f+=bubble;s=T.svg_layer(f)
 layer=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 cx,cy,z=camera;cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));im=im.transform((1920,1080),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
 if save:(O/'source_frames'/f'{t:08.3f}.svg').write_text(s)
 return im,act

def stills():
 times=[(a+b)/2 for a,b,_,_ in SHOTS]+[129,131,134.4,147.9,150.5,167,175,185,191,198,238,245]
 contact=Image.new('RGB',(1920,390*math.ceil(len(times)/3)),'#f1e1bf');dr=ImageDraw.Draw(contact)
 for j,t in enumerate(times):
  im,act=render(t,True);im.save(O/'stills'/f'{t:.3f}.jpg',quality=94);im.thumbnail((640,360));x=j%3*640;y=j//3*390;contact.paste(im,(x,y));dr.text((x+10,y+364),f'{t:.3f} / {act}',fill=T.INK)
 contact.save(O/'Sequence_02_Contact_Sheet.jpg',quality=92)
 print('stills',len(times),'checks',len(CHECKS),flush=True)
def movie():
 source=IO.provenance()
 N=round((252-120)*24);silent=O/'sequence_02_silent.mp4';final=O/'Sequence_02_120_to_252s_1080p.mp4';start=time.time()
 log=open(O/'encode.log','w');p=subprocess.Popen([T.FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)],stdin=subprocess.PIPE,stdout=log,stderr=log)
 try:
  for i in range(N):
   t=120+i/24;im,act=render(t);p.stdin.write(im.tobytes())
   if i%240==0:print(i,N,act,'elapsed',round(time.time()-start,1),flush=True)
 finally:p.stdin.close()
 assert p.wait()==0;log.close()
 subprocess.run([T.FF,'-y','-i',str(silent),'-ss','120','-i',str(R/'inputs/narration.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t','132','-movflags','+faststart',str(final)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'mux.log','w'))
 (O/'render_checks.json').write_text(json.dumps({'scope':'internal full-film sequence 02, not final film','frames':N,'sourceAudioRange':[120,252],'dialogueChecks':CHECKS,'listeningVerified':False,'phonemeAlignmentVerified':False,'userApprovalGateRequired':False,'sourceProvenance':source},indent=2));print('DONE',final,final.stat().st_size,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--render',action='store_true');args=parser.parse_args();prepare();movie() if args.render else stills()
