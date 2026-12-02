import sys,math,wave,subprocess
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw

sys.path.insert(0,'scripts')
import rebuild_shape_profiles as rig
import editorial_family_cast as art

O=Path('approvals/film_segments');O.mkdir(parents=True,exist_ok=True)
INK='#332f30';FPS=24;DUR=60.0;W,H=1920,1080
A=rig.make_assets()

# Sprite space (440x640 PNG): garment x161-258 y327-492, face x118-333 y126-321,
# ground contact y=564, hand(g)=((105+45g)*2,(229-31g)*2), ear=(156,164).
GR=564.0
def put(n,fx,ground,s,**kw):
 ear=kw.pop('_phone_ear',0)
 sp=rig.sprite(A,n,'profile',**kw)
 if ear:
  # arm goes on a layer BEHIND the body so nothing crosses the face;
  # only the hand and phone peek at the ear.
  lay=Image.new('RGBA',sp.size,(0,0,0,0))
  rig.arm(ImageDraw.Draw(lay),n,(105,177),(74,86))
  sp=Image.alpha_composite(lay,sp)
  dd=ImageDraw.Draw(sp)
  dd.ellipse((140,152,174,186),fill=art.cast[n]['skin'],outline=INK,width=2)
  dd.rounded_rectangle((146,148,176,184),4,fill='#4a4448',outline=INK,width=2)
  dd.line((152,154,168,154),fill='#8a8a92',width=1)
 sp=sp.resize((int(sp.width*s),int(sp.height*s)),Image.Resampling.LANCZOS)
 return sp,(int(fx-105*s),int(ground-GR*s)),s
def hand_at(pos,s,g,sw=0):
 return (pos[0]+(105+12*sw+45*g)*2*s, pos[1]+(229-31*g-2*abs(sw))*2*s)
def face_front(pos,s):return pos[0]+333*s
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def lerp(a,b,q):return a+(b-a)*q
def tr(t,a,b):return ease((t-a)/(b-a))

def inkline(d,pts,col,w):
 d.line([(x,y) for x,y in pts],fill=INK,width=(w+3)*2,joint='curve')
 d.line([(x,y) for x,y in pts],fill=col,width=w*2,joint='curve')

# tall mug: body y-34s..y+8s around anchor y (bottom y+8s), rim ellipse, right arc handle, crack
def cup(d,x,y,s,crack=1,shine=0):
 d.rounded_rectangle((x-20*s,y-34*s,x+20*s,y+8*s),6*s,fill='#e6ad67',outline=INK,width=max(2,int(2.6*s)))
 d.ellipse((x-20*s,y-38*s,x+20*s,y-24*s),fill='#f2cf9a',outline=INK,width=max(2,int(2.4*s)))
 d.ellipse((x-14*s,y-36*s,x+14*s,y-26*s),fill='#8a5a3c')
 d.arc((x+14*s,y-30*s,x+42*s,y+2*s),270,90,fill=INK,width=max(2,int(2.6*s)))
 d.arc((x+19*s,y-25*s,x+37*s,y-3*s),270,90,fill=INK,width=max(2,int(1.8*s)))
 d.rectangle((x-14*s,y+7*s,x+14*s,y+10*s),fill='#c98d4e')
 if crack:
  d.line([(x-6*s,y-24*s),(x-2*s,y-16*s),(x-5*s,y-8*s),(x-1*s,y-2*s)],fill='#8a5a3c',width=max(2,int(1.7*s)))
  d.line([(x-6*s,y-24*s),(x-2*s,y-16*s),(x-5*s,y-8*s),(x-1*s,y-2*s)],fill='#fff3d2',width=max(1,int(1.0*s)))
 if shine:d.arc((x-24*s,y-40*s,x+2*s,y-14*s),210,260,fill='#fff6dd',width=max(3,int(3.0*s)))

def hand(d,x,y,skin,rx=13,ry=10):
 d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=skin,outline=INK,width=2)
def phone(d,x,y,s=1):
 d.rounded_rectangle((x-7*s,y-12*s,x+7*s,y+12*s),3*s,fill='#4a4448',outline=INK,width=2)
 d.line((x-3*s,y-7*s,x+3*s,y-7*s),fill='#8a8a92',width=1)

def wall_room(d,fy=880,light='#f0eae1',floor='#e1d9cf'):
 d.rectangle((0,0,W,fy),fill=light);d.rectangle((0,fy,W,H),fill=floor)
 for i in range(6):d.line((0,fy+18+i*32,W,fy+18+i*32),fill='#d8cdbf',width=2)
def kitchen_bg(d):
 wall_room(d)
 d.rectangle((990,770,1830,790),fill='#c9b29e',outline=INK,width=3)          # counter slab
 d.rectangle((1000,790,1830,1010),fill='#bfa88f',outline=INK,width=3)
 for x0 in (1060,1290):d.rectangle((x0,830,x0+200,866),fill='#a98f74',outline='#725d50',width=2)
 d.ellipse((1200,758,1540,790),fill='#9db3b5',outline=INK,width=3)           # basin inset
 d.ellipse((1215,764,1525,784),outline='#7f9a9c',width=2)
 inkline(d,[(1400,760),(1400,700),(1330,700),(1330,716)],'#8a8f96',6)        # tap
 d.rectangle((120,140,740,650),fill='#f7f2e0',outline='#8a6b4a',width=6)
 for x0 in (270,430,590):d.line((x0,140,x0,650),fill='#8a6b4a',width=7)
 d.line((120,395,740,395),fill='#8a6b4a',width=7)
 d.rectangle((88,120,120,700),fill='#a58a75',outline=INK,width=3)
 d.rectangle((740,120,772,700),fill='#a58a75',outline=INK,width=3)
 d.polygon((160,660,700,660,880,900,0,900),fill='#ece4cf')
 d.ellipse((1150,120,1290,260),outline='#e5d9c2',width=4)
 d.line((1220,150,1220,190),fill='#b7a88f',width=4);d.line((1220,190,1250,205),fill='#b7a88f',width=4)
def shelf_wall(d,cup_on=1):
 d.rectangle((1300,832,1800,846),fill='#a58a75',outline=INK,width=3)
 for bx in (1360,1720):d.polygon((bx,846,bx+26,846,bx,896),fill='#8a6b4a',outline=INK)
 if cup_on:cup(d,1620,832,1.5,crack=1)
 d.rectangle((1360,560,1760,574),fill='#a58a75',outline=INK,width=3)
 d.rounded_rectangle((1440,502,1520,558),5,fill='#8fa9ab',outline=INK,width=2)
 d.rounded_rectangle((1580,510,1680,558),5,fill='#b58a5f',outline=INK,width=2)
def amena_room(d):
 wall_room(d,fy=860,light='#f3ebe0',floor='#dcd2c2')
 d.rectangle((150,170,560,540),fill='#f7f1df',outline='#8a6b4a',width=6)
 d.line((355,170,355,540),fill='#8a6b4a',width=6);d.line((150,355,560,355),fill='#8a6b4a',width=6)
 d.polygon((200,560,520,560,600,830,140,830),fill='#ede5cf')
 d.rectangle((1460,700,1830,742),fill='#c9b29e',outline=INK,width=3)
 d.line((1530,742,1530,860),fill='#725d50',width=8);d.line((1760,742,1760,860),fill='#725d50',width=8)
 d.rounded_rectangle((1600,642,1680,700),6,fill='#8fa9ab',outline=INK,width=3)
def window_view_bg(d):
 wall_room(d,light='#f1ebe3')
 d.rectangle((1060,120,1830,700),fill='#f5f4e8',outline='#8a6b4a',width=8)
 d.line((1445,120,1445,700),fill='#8a6b4a',width=8);d.line((1060,410,1830,410),fill='#8a6b4a',width=8)
 for x0 in (1160,1620):d.line((x0,120,x0,700),fill='#9d7c55',width=5)
 d.ellipse((280,170,460,330),fill='#fbf7df')
 d.polygon((1120,700,1780,700,1880,920,1000,920),fill='#ece4cf')

SHOTS=[(0,4.8),(4.8,13.5),(13.5,21.5),(21.5,28.3),(28.3,33.9),(33.9,42.0),(42.0,48.0),(48.0,54.5),(54.5,60.0)]

def draw_shot(i,t):
 im=Image.new('RGB',(W,H),'#f0ece6');d=ImageDraw.Draw(im)
 st=t-SHOTS[i][0];dur=SHOTS[i][1]-SHOTS[i][0]
 if i==0:  # S01 hook — washing the old cup in the basin
  kitchen_bg(d)
  g=.55+.06*math.sin(t*3.1)
  sp,pos,s=put('mitu',1250,930,.82,gest=g,move=0)
  im.paste(sp,pos,sp);d=ImageDraw.Draw(im)
  hx,hy=hand_at(pos,s,g)
  cup(d,1405,782,1.35,crack=1)
  d.rounded_rectangle((hx-20*s,hy-2*s,hx+26*s,hy+14*s),5,fill='#e8e2d6',outline=INK,width=2)  # cloth at cup base
  if (int(t*24)%24)<12:d.line((1398,700,1398,745),fill='#b9d4d8',width=4)
 elif i==1:  # S02 crack close-up — hands + cloth, cup on surface
  d.rectangle((0,0,W,H),fill='#f2ebe1')
  d.rectangle((0,810,W,H),fill='#e3d9c9');d.line((0,810,W,810),fill=INK,width=3)
  cx=940;cy=806-8*5.2
  wip=math.sin(st*2.4)*55
  inkline(d,[(cx-520,1010),(cx-380,930),(cx-140,700)],'#e5ddd5',24)   # left forearm to cup wall
  hand(d,cx-118,690,art.cast['mitu']['skin'],24,18)
  cup(d,cx,cy,5.2,crack=1,shine=1)
  # left fingers wrap over the rim
  for k in range(4):
   fx0=cx-96+k*44
   d.rounded_rectangle((fx0,cy-205,fx0+34,cy-150),14,fill=art.cast['mitu']['skin'],outline=INK,width=3)
  # right hand holds the cloth wiping the rim
  inkline(d,[(cx+520,1020),(cx+360,940),(cx+120+wip*.4,660)],'#e5ddd5',24)
  hand(d,cx+120+wip*.4,660,art.cast['mitu']['skin'],24,18)
  d.rounded_rectangle((cx+60+wip,cy-206,cx+164+wip,cy-150),10,fill='#e8e2d6',outline=INK,width=3)
  for k in range(3):
   by=cy-40+((t*26+k*30)%80)
   d.ellipse((cx-70+k*16,by,cx-61+k*16,by+10),fill='#dcebee')
 elif i==2:  # S03 — carries cup, places on the reachable shelf
  shelf_wall(d,cup_on=0)
  ca=tr(st,1.7,3.6)
  g=lerp(.8,.9,ca)*(1-ca)+.12*ca
  sp,pos,s=put('mitu',1240,940,.9,gest=g if ca<1 else .12,move=0)
  im.paste(sp,pos,sp);d=ImageDraw.Draw(im)
  if ca<1:
   hx,hy=hand_at(pos,s,lerp(.8,.45,ca))
   cupx=lerp(hx+26,1620,max(0,ca-.35)/.65);cupy=lerp(hy+4,832,max(0,ca-.35)/.65)-70*math.sin(ca*math.pi)
   cup(d,cupx,cupy,1.5,crack=1)
 elif i==3:  # reflective beat — she looks at the cup on the shelf
  shelf_wall(d)
  bob=1.4*math.sin(t*1.9)
  sp,pos,s=put('mitu',1220,940,.9,gest=.12,move=0)
  im.paste(sp,(pos[0],int(pos[1]+bob)),sp)
  d=ImageDraw.Draw(im)
  d.ellipse((1560,340,1620,392),outline='#e5d9c2',width=3)
 elif i==4:  # S04 — phone rings on the counter, she picks it up to her ear
  kitchen_bg(d)
  px,py=1440,758
  if st<2.25 and (int(st*8)%2)==0:
   for k in range(3):d.arc((px-60+k*9,py-96,px+60-k*9,py+2),200,340,fill='#b58a5f',width=3)
  d.rounded_rectangle((px-26,py-26,px+26,py+14),6,fill='#4a4448',outline=INK,width=3)
  pick=tr(st,2.3,3.4)
  g=lerp(.15,.9,pick)
  sp,pos,s=put('mitu',1300,930,.82,gest=0 if pick>=1 else g,move=0,_phone_ear=1 if pick>=1 else 0)
  im.paste(sp,pos,sp);d=ImageDraw.Draw(im)
  if pick<1:
   hx,hy=hand_at(pos,s,g)
   qx=lerp(px,hx+6,pick);qy=lerp(py-6,hy-8,pick)
   phone(d,qx,qy,1.4)
   if pick<.4 and (int(t*24)%10)<5:
    d.ellipse((qx-30,qy-40,qx-20,qy-30),outline='#b58a5f',width=3)
 elif i in (5,7):  # S05/S07 — Amena at her end of the call
  amena_room(d)
  talk=(29.2<t<33.9) if i==5 else (44.05<t<48.0)
  mo=talk and math.sin(t*9)>.1
  nod=(1.1*math.sin(t*1.7)) if i==7 else (0.7*math.sin(t*1.3))
  sp,pos,s=put('amena',1150,930,.9,gest=.55,move=0,mouth=mo,_phone_ear=1)
  im.paste(sp,(pos[0],int(pos[1]-abs(nod)*3)),sp)
  d=ImageDraw.Draw(im)
 elif i==6:  # S06 — Mitu at the window, the excuse
  window_view_bg(d)
  mo=(35.9<t<39.5) and math.sin(t*9)>.1
  sp,pos,s=put('mitu',880,940,.85,gest=.15,move=0,mouth=mo,_phone_ear=1)
  im.paste(sp,pos,sp)
  d=ImageDraw.Draw(im)
 else:  # S08 — after the call, chest thumps
  shelf_wall(d)
  th=tr(t,55.2,56.4)*(1-tr(t,57.6,58.6))
  sp,pos,s=put('mitu',1220,940,.88,gest=.1,move=0)
  im.paste(sp,(pos[0],int(pos[1]-th*10)),sp)
  d=ImageDraw.Draw(im)
  if th>.4 and (int(t*24)%10)<5:
   d.ellipse((pos[0]+230*s,pos[1]+360*s,pos[0]+280*s,pos[1]+410*s),outline='#c98d7a',width=3)
 return im

ZOOMS={0:1.03,1:1.07,2:1.05,3:1.04,4:1.04,5:1.03,6:1.04,7:1.03,8:1.05}
def frame(i,t):
 base=draw_shot(i,t)
 z=1+(ZOOMS[i]-1)*tr(t-SHOTS[i][0],.4,SHOTS[i][1]-SHOTS[i][0]-.4)
 if z>1.002:
  cw,ch=int(W/z),int(H/z);x0=(W-cw)//2;y0=(H-ch)//2
  base=base.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.Resampling.LANCZOS)
 f=min(tr(t-SHOTS[i][0],0,.35),tr(SHOTS[i][1]-t,0,.35))
 if f<1:base=Image.blend(Image.new('RGB',(W,H),'#f0ece6'),base,f)
 return base

def render_video(path):
 import imageio_ffmpeg
 exe=imageio_ffmpeg.get_ffmpeg_exe()
 enc=subprocess.Popen([exe,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 try:
  for i in range(1440):
   t=i/FPS
   si=min(len(SHOTS)-1,next(j for j,(a,b) in enumerate(SHOTS) if t<b))
   enc.stdin.write(frame(si,t).tobytes())
   if i%240==0:print(i,'/1440',flush=True)
  enc.stdin.close()
  if enc.wait()!=0:raise RuntimeError('encode failed')
 except BaseException:enc.kill();raise
 print('video saved',path,flush=True)

def sr_read():
 w=wave.open('inputs/narration.wav');sr=w.getframerate()
 d=np.frombuffer(w.readframes(int(sr*DUR)),dtype=np.int16).astype(np.float32)/32768.
 return sr,d
def build_sfx(sr):
 n=int(sr*DUR);out=np.zeros(n,np.float32);rng=np.random.default_rng(7)
 def add(sig,t0):
  i0=int(t0*sr);L=min(len(sig),n-i0)
  if L>0:out[i0:i0+L]+=sig[:L]
 nz=rng.standard_normal(n);nz=np.convolve(nz,np.ones(48)/48,'same')
 out+=nz*0.006
 x=np.arange(int(sr*8.4))/(sr*8.4)
 wat=np.convolve(rng.standard_normal(len(x)),np.ones(10)/10,'same')
 ramp=np.clip((x-7.2)/1.1,0,1);ramp=ramp*ramp*(3-2*ramp)
 wat=wat*np.sin(2*np.pi*1.6*x*.35)**2*(1-.55*ramp)
 add(wat*.10,5.0)
 for td in (0.7,3.4,6.1):
  dp=np.zeros(int(sr*.09));k=int(sr*.004)
  dp[:k]=np.sin(2*np.pi*1900*np.arange(k)/sr)*np.exp(-np.arange(k)/(k*.4))
  add(dp*.08,5.0+td)
 def thock(f,t0,a=.10):
  L=int(sr*.12);sg=np.sin(2*np.pi*f*np.arange(L)/sr)*np.exp(-np.arange(L)/(sr*.02))
  add(sg*a,t0)
 thock(120,14.1,.12);thock(300,14.15,.05)
 thock(880,19.0,.05)
 thock(140,20.9,.12);thock(320,20.96,.05)
 def ring(t0):
  for k in range(2):
   L=int(sr*.38);tt=np.arange(L)/sr
   sig=(np.sin(2*np.pi*425*tt)+np.sin(2*np.pi*478*tt))*.5
   sig*=np.minimum(1,tt*40)*np.minimum(1,(L/sr-tt)*40)
   add(sig*.11,t0+k*.5)
 ring(28.45);ring(29.55)
 thock(1500,30.6,.05);thock(900,30.68,.04)
 thock(1200,54.55,.06);thock(700,54.63,.05)
 for b0 in (43.6,44.4,45.1,46.3):
  L=int(sr*.22);tt=np.arange(L)/sr
  f0=2400+600*np.sin(2*np.pi*18*tt)
  ch=np.sin(2*np.pi*np.cumsum(f0)/sr)*np.exp(-tt*9)
  add(ch*.045,b0)
 for h0 in (55.6,56.5,57.4):
  L=int(sr*.5);tt=np.arange(L)/sr
  hb=np.sin(2*np.pi*58*tt)*np.exp(-tt*10)
  add(hb*.16,h0)
 return out
def render_audio(path):
 sr,nar=sr_read();n=len(nar)
 sfx=build_sfx(sr)[:n]
 mix=np.clip(nar*.97+sfx,-.98,.98)
 w=wave.open(str(path),'w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
 w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
 print('audio saved',path,flush=True)

if __name__=='__main__':
 if '--frames-only' in sys.argv:
  for t in [2,7,10,16,20,25,29.5,32,36,40,45,50,57]:
   si=min(len(SHOTS)-1,next(j for j,(a,b) in enumerate(SHOTS) if t<b))
   frame(si,t).save('/home/user/fm3-%g.png'%t)
  print('samples saved');sys.exit()
 render_video(O/'first_minute_1080p.mp4')
 render_audio(O/'first_minute_mix.wav')
