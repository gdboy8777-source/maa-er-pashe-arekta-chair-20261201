"""Film sequence 03: 252–430.45s. Internal production, not an approval clip."""
from pathlib import Path
from io import BytesIO
from copy import deepcopy
import math,json,subprocess,argparse,xml.etree.ElementTree as ET,time
from PIL import Image,ImageDraw
import film_dialogue_runtime as F
import film_sequence_io as IO
import build_environment_redesign_v3 as V
T,A,M,E=F.T,F.A,F.M,F.E;R=T.ROOT;O=R/'production/full_film_v1/sequence_03';O.mkdir(exist_ok=True,parents=True)
for d in ['stills','source_frames']:(O/d).mkdir(exist_ok=True)
SHOTS=[(252,256,'E03','years-pass'),(256,262,'E04','greens'),(262,267.6,'E04','tea-handover'),(267.6,274.2,'E04','hesitation'),(274.2,276.7,'E04','what-happened'),(276.7,284.68,'E04','proposal'),(284.68,290.3,'E04','cup-stumble'),(290.3,306.3,'E04','karim-description'),(306.3,312,'E04','challenge'),(312,318.68,'E04','eight-years'),(318.68,328.16,'E04','accusation'),(328.16,352.8,'E04','money-not-conversation'),(352.8,360.7,'E04','leaving'),(360.7,374.3,'E11','mahbub-listens'),(374.3,379.15,'E11','mitu-objection'),(379.15,387.6,'E11','mother-is-human'),(387.6,402.1,'E12','rakib-money'),(402.1,415,'E10','last-shared-meal'),(415,421.4,'E12','rakib-excuse'),(421.4,430.45,'E10','self-recognition')]
BG={};CHECKS=[]
def prepare():
 for code in {s[2] for s in SHOTS}:
  p=next((R/'approvals/environment_redesign_v3/backgrounds').glob(code+'-*.svg'));rt=ET.parse(p).getroot()
  if code=='E04':T.remove_objects(rt,{'P01-cracked-memory-cup','service-cup'})
  BG[code]=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=ET.tostring(rt)))).convert('RGB')
def render(t,save=False):
 i=next(i for i,s in enumerate(SHOTS) if s[0]<=t<s[1]);a,b,code,act=SHOTS[i];u=t-a;dur=b-a;im=BG[code].copy();f='';cast=[];camera=(960,540,1.0);extra=[]
 def actor(n,x,g=1000,k=1.1,po=None,em='neutral',**kw):
  nonlocal f
  s,m=F.render_actor(n,t,x,g,k,po,emotion_name=em,seed={'mitu':1,'amena':2,'rakib':6,'mahbub':8}.get(n,9),**kw);f+=s;cast.append(m)
 def phone(n,x,g=1000,k=1.1,po=None,em='worried',**kw):
  nonlocal f
  po=deepcopy(po or A.POSES['rest']);po[0]=((132,302),(143,210),'hold',-8);actor(n,x,g,k,po,em,**kw);wx,wy=T.world(po[0][1],x,g,k,n,kw.get('lean',0),kw.get('dy',0));f+=T.phone(wx-5*k,wy-6*k,k)
 def cup_pose(cx,cy,x=1255,g=1055,k=1.1,base=None):return T.target_pose('mitu',[(0,cx-14,cy-10)],x,g,k,base or A.POSES['rest'])
 if act=='years-pass':
  actor('amena',1240,995,1.00,A.POSES['rest'],'sad',look=-2,nod=4)
  # Shadows drift across the courtyard in a quiet time passage, no flashing date counter.
  q=A.ramp(u,0,dur);f+=E.path(f'M0 990L{430+q*370} 900L{700+q*250} 1080H0Z','#594c3a','none',0).replace('/>',' opacity=".07"/>')
 elif code=='E04':
  extra=[[1138,310,1275,442]]
  if act=='greens':
   x,g,k=840,1118,1.08;cx,cy=856,947
   q=(math.sin(u*1.4)+1)/2;px=A.mix(848,913,q);py=A.mix(931,871,q)
   po=T.target_pose('amena',[(0,px,py),(1,cx+47,cy-15)],x,g,k,A.POSES['rest']);actor('amena',x,g,k,po,'thinking',seated='floor',look=-2,nod=7)
   f+=V.bowl(cx,cy,1.15)
   for j in range(10):f+=E.ell(cx-35+j*8,cy-7-j%3*4,11,5,'#4e7a3e',T.INK,1.3)
   f+=E.path(f'M{px} {py}q-13-19-25-8q5 18 25 8Z','#588943',T.INK,1.7)
   actor('mitu',1290,1000,1.09,A.POSES['rest'],'thinking',look=-2)
  elif act=='tea-handover':
   q=A.ramp(u,.6,3.8);cx=A.mix(1155,1198,q);cy=A.mix(799,835,q)
   po=T.target_pose('mitu',[(0,cx-12,cy-9)],1255,1055,1.1,A.POSES['rest']);actor('mitu',1255,1055,1.1,po,'thinking',seated=True,nod=3,look=-2)
   po=T.target_pose('amena',[(1,cx+17,cy-7)],1020,1000,1.07,A.POSES['rest']);po=A.blendpose(po,A.POSES['rest'],A.ramp(u,3.7,5.3));actor('amena',1020,1000,1.07,po,'affection',look=2,nod=-2)
   f+=E.cup(cx,cy,.86)
  elif act=='leaving':
   actor('amena',820,1118,1.08,A.POSES['rest'],'hurt',seated='floor',look=2,nod=6)
   root=lambda z:A.mix(1260,1700,A.ramp(z,.9,6.7));x=root(u);feet=A.footcycle('mitu',u,root,1.08,(.9,6.7));po=deepcopy(A.POSES['rest']);actor('mitu',x,1000,1.08,po,'hurt',feet=feet,look=2,lean=2,nod=4)
   # Cup stays on service table once she leaves; no unexplained travelling memory cup.
   f+=E.cup(900,827,.86)
  else:
   mx,mg,mk=820,1118,1.08;dx,dg,dk=1255,1055,1.10;cx,cy=1198,835
   if act=='cup-stumble':
    catch=A.pulse(u,.25,.64,1.35);cx-=19*catch;cy+=26*catch;po=cup_pose(cx,cy);po=T.target_pose('mitu',[(1,cx+27,cy-4)],dx,dg,dk,po);mem='surprise';dlean=-2*catch;dnod=-3
   elif act in ['challenge','accusation']:
    # Seated refusal grows into a single forward torso beat; cup remains secured in left hand.
    po=A.posekeys(u,[(0,'rest'),(.7,'open'),(2,'point'),(3.5,'heart'),(dur,'heart')]);po=cup_pose(cx,cy,base=po);mem='angry';dlean=-3*A.pulse(u,.2,1.4,3.5);dnod=-3
   elif act=='money-not-conversation':
    po=cup_pose(cx,cy,base=A.POSES['rest']);mem='guilty';dlean=-1;dnod=5*A.ramp(u,.8,5)
   else:
    po=cup_pose(cx,cy,base=A.POSES['rest']);mem='thinking' if act in ['hesitation','what-happened'] else 'disbelief';dlean=0;dnod=3
   actor('mitu',dx,dg,dk,po,mem,seated=True,lean=dlean,nod=dnod,look=-2)
   f+=E.cup(cx,cy,.86)
   if act in ['hesitation','proposal','karim-description']:
    # Fingers work the sari edge in the lap, not a stock handwave.
    move=3*math.sin(u*1.1);po=T.target_pose('amena',[(0,801+move,915),(1,831-move,916)],mx,mg,mk,A.POSES['rest']);em='worried';nod=6
   elif act=='money-not-conversation':
    po=A.posekeys(u,[(0,'heart'),(2,'open'),(6,'rest'),(8.4,'open'),(12,'heart'),(16,'open'),(20,'rest'),(dur,'rest')]);em='hurt';nod=-3*A.ramp(u,0,3)
   elif act=='eight-years':po=A.POSES['rest'];em='sad';nod=3
   else:po=A.POSES['heart'];em='hurt';nod=5
   actor('amena',mx,mg,mk,po,em,seated='floor',nod=nod,look=2)
   # Quiet steam from the freshly served cup only during the early tea beat.
   if t<284:
    for j in range(2):
     q=(t*.3+j*.5)%1;f+=E.path(f'M{cx+4*math.sin(t+j)} {cy-33-q*26}q-8-14 0-22','none','#f4e9cf',2).replace('/>',f' opacity="{.18*math.sin(q*math.pi)}"/>')
  camera=(1040,565,1.0)
 elif code=='E11':
  # Couple staged facing each other across real floor space, not pasted over sofa arms.
  if act=='mahbub-listens':
   mp=A.posekeys(u,[(0,'rest'),(2.7,'think'),(5.5,'rest'),(7.6,'open'),(11,'heart'),(dur,'rest')]);dp=A.POSES['cross'];em='thinking'
  elif act=='mother-is-human':
   mp=A.posekeys(u,[(0,'rest'),(1.4,'open'),(4,'heart'),(6,'open'),(dur,'rest')]);dp=A.POSES['rest'];em='affection'
  else:
   mp=A.POSES['rest'];dp=A.posekeys(u,[(0,'cross'),(.9,'open'),(2.7,'heart'),(dur,'heart')]);em='thinking'
  actor('mahbub',1135,1000,1.15,mp,em,look=-2,nod=2*A.pulse(u,1,2,3.8))
  actor('mitu',790,1000,1.10,dp,'hurt' if act!='mother-is-human' else 'thinking',look=2,nod=3,lean=2 if act=='mitu-objection' else 0)
  camera=(985,560,1.03)
 elif code=='E12':
  if act=='rakib-money':
   po=A.posekeys(u,[(0,'rest'),(3,'open'),(6,'point'),(9,'open'),(dur,'heart')]);em='worried';nod=-2
  else:po=A.POSES['think'];em='guilty';nod=5
  phone('rakib',1050,1000,1.12,po,em,look=-2,nod=nod)
  camera=(1030,565,1.03)
 elif act=='last-shared-meal':
  phone('mitu',1110,1000,1.14,A.posekeys(u,[(0,'heart'),(3,'rest'),(5,'open'),(8,'rest'),(dur,'rest')]),'hurt',look=-2,nod=4)
  camera=(1090,565,1.03)
 elif act=='self-recognition':
  ear=deepcopy(A.POSES['rest']);ear[0]=((132,302),(143,210),'hold',-8);po=A.blendpose(ear,A.POSES['heart'],A.ramp(u,.4,2.4));actor('mitu',1110,1000,1.14,po,'guilty',look=-2,nod=5*A.ramp(u,1,4))
  wx,wy=T.world(po[0][1],1110,1000,1.14,'mitu');f+=T.phone(wx-5*1.14,wy-6*1.14,1.14);camera=(1090,565,1.03)
 if code not in ['E11']:
  for j in range(7):
   xx=350+(j*149%1090)+7*math.sin(t*.27+j);yy=390+((j*83+t*(5+j%3))%490);f+=f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="1.5" fill="#ffe2a8" opacity=".18" stroke="none"/>'
 bub,check=F.bubble(t,cast,camera,extra)
 if check:CHECKS.append(dict(time=round(t,4),shot=act,**check));assert check['speaker_visible'],check
 s=T.svg_layer(f+bub);layer=Image.open(BytesIO(T.cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 cx,cy,z=camera;cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));im=im.transform((1920,1080),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
 if save:(O/'source_frames'/f'{t:08.3f}.svg').write_text(s)
 return im,act

def stills():
 times=[(a+b)/2 for a,b,_,_ in SHOTS]+[257.5,264.7,269.7,280.8,285.4,335,347]
 contact=Image.new('RGB',(1920,390*math.ceil(len(times)/3)),'#f1e1bf');dr=ImageDraw.Draw(contact)
 for j,t in enumerate(times):
  im,act=render(t,True);im.save(O/'stills'/f'{t:.3f}.jpg',quality=94);im.thumbnail((640,360));x=j%3*640;y=j//3*390;contact.paste(im,(x,y));dr.text((x+10,y+364),f'{t:.3f} / {act}',fill=T.INK)
 contact.save(O/'Sequence_03_Contact_Sheet.jpg',quality=92);print('stills',len(times),'checks',len(CHECKS),flush=True)
def movie():
 source=IO.provenance()
 N=round((430.45-252)*24);silent=O/'sequence_03_silent.mp4';final=O/'Sequence_03_252_to_430s_1080p.mp4';start=time.time();log=open(O/'encode.log','w')
 p=subprocess.Popen([T.FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)],stdin=subprocess.PIPE,stdout=log,stderr=log)
 try:
  for i in range(N):
   im,act=render(252+i/24);p.stdin.write(im.tobytes())
   if i%240==0:print(i,N,act,'elapsed',round(time.time()-start,1),flush=True)
 finally:p.stdin.close()
 assert p.wait()==0;log.close();subprocess.run([T.FF,'-y','-i',str(silent),'-ss','252','-i',str(R/'inputs/narration.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t',str(N/24),'-movflags','+faststart',str(final)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'mux.log','w'))
 (O/'render_checks.json').write_text(json.dumps({'scope':'internal full-film sequence 03, not final film','frames':N,'sourceAudioRange':[252,252+N/24],'dialogueChecks':CHECKS,'listeningVerified':False,'phonemeAlignmentVerified':False,'userApprovalGateRequired':False,'sourceProvenance':source},indent=2));print('DONE',final,final.stat().st_size,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--render',action='store_true');args=parser.parse_args();prepare();movie() if args.render else stills()
