"""Original Mitu action-study reel; 12 x 10s, 1920x1080, 24fps, silent.
Procedural layered SVG / raster pose animation, not dialogue sync or finished animation.
"""
import sys, math, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cairosvg, imageio_ffmpeg
sys.path.insert(0,str(Path(__file__).parent))
import editorial_family_cast as art
from build_turnaround_study import angled_body,xform_head
import build_walk_cycle_test as walk

W,H=1920,1080; S=2; FPS=24; N=2880
OUT=Path('approvals/animation_tests/mitu_actions_2min_1080p.mp4')
INK='#38353a'; SKIN=art.cast['mitu']['skin']; CLOTH=art.cast['mitu']['clothes']
font='/usr/share/fonts/truetype/dejavu/'
FT=ImageFont.truetype(font+'DejaVuSerif.ttf',50);FS=ImageFont.truetype(font+'DejaVuSans.ttf',25);FB=ImageFont.truetype(font+'DejaVuSans-Bold.ttf',23)
SCENES=['SIDE WALK / grounded steps','BACK WALK / receding steps','SIDE TALK / thought & reply','SIT & STAND / weight shift','REACH & GRAB / cup','THROW / anticipation & release','CATCH / follow & absorb','JUMP / anticipation & landing','FALL & RECOVER / balance','CLIMB / alternating hands & feet','SIDE TALK / gesture and pauses','WALK TO SIT / linking actions']
def ease(x):
 x=max(0.,min(1.,x));return x*x*(3-2*x)
def interp(a,b,x): return a+(b-a)*x
def tr(t,a,b):return ease((t-a)/(b-a))
def svg(fragment):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="320" viewBox="0 -15 220 320">{art.svg_defs()}{fragment}</svg>'
 return Image.open(BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=440,output_height=640))).convert('RGBA')
def assets():
 result={}
 for view in ('profile','back'):
  ts=[]; hs=[]
  for i in range(6):
   art.INK_FRAME=i
   group=ET.fromstring('<svg>'+angled_body('mitu',view)+'</svg>')[0]; k=next(j for j,e in enumerate(group) if e.get('fill')==CLOTH)
   pieces=''.join(ET.tostring(e,encoding='unicode') for e in list(group)[k:k+4])
   pressure=art.pressure_arc((134,164),(137,205),(140,246),seed='profile-garment' if view=='profile' else 'back-garment',base=1.65,extra=.4)
   ts.append(svg(f'<g transform="{group.get("transform")}">{pieces}{pressure}</g>'))
   if view=='profile':
    hairink=art.pressure_arc((70,65),(62,37),(80,23),seed='profile-hair-a',base=1.7,extra=.4)+art.pressure_arc((80,23),(99,12),(119,20),seed='profile-hair-b',base=1.7,extra=.4)
    ink=f'<g transform="translate(105 149) scale(1.35) translate(-105 -120)"><g transform="translate(105 0) scale(.98 1) translate(-105 0)">{hairink}</g></g>'
   else: ink=''
   hs.append(svg(xform_head('mitu',view)+ink))
  result[view]=(ts,hs)
 art.INK_FRAME=0
 return result
class Canvas:
 def __init__(self,im):self.im=im;self.d=ImageDraw.Draw(im)
 def box(self,b):return tuple(int(v*S) for v in b)
 def line(self,p,fill,width):self.d.line([(int(x*S),int(y*S)) for x,y in p],fill=fill,width=max(1,int(width*S)),joint='curve')
 def rect(self,b,fill,outline=None,width=1,r=0):
  if r:self.d.rounded_rectangle(self.box(b),int(r*S),fill=fill,outline=outline,width=width*S)
  else:self.d.rectangle(self.box(b),fill=fill,outline=outline,width=width*S)
 def ellipse(self,b,fill,outline=None,width=1):self.d.ellipse(self.box(b),fill=fill,outline=outline,width=width*S)
 def text(self,xy,text,font,fill):self.d.text((int(xy[0]*S),int(xy[1]*S)),text,font=font,fill=fill)

def jointline(d,pts,col,w):
 p=[(int(x*2),int(y*2)) for x,y in pts]
 d.line(p,fill=INK,width=(w+3)*2,joint='curve');d.line(p,fill=col,width=w*2,joint='curve')
 for x,y in p:
  r=w;d.ellipse((x-r,y-r,x+r,y+r),fill=col)

def person(t,view,phase=0,step=0,lower=0,arms=None,mouth=0,feet=None,seated=False,head_angle=0,blink=0):
 """Local pose. Feet and hand endpoints are held in local rig coordinates."""
 im=Image.new('RGBA',(440,640));d=ImageDraw.Draw(im); back=view=='back'; bob=-2*abs(math.sin(phase*math.pi)) if step else 0
 y=lower+bob
 for j,sgn in enumerate((-1,1)):
  dx=sgn*math.sin(phase*2*math.pi)*step
  lift=max(0,sgn*math.cos(phase*2*math.pi))*step*.42
  footx=(95 if back and j==0 else 115 if back else 105)+dx
  footy=282-lift
  if feet is not None: footx,footy=feet[j]
  hipx=(96 if back and j==0 else 114 if back else 105)
  if lower:footx+=sgn*lower*.27
  if seated:footx=interp(footx,135+j*12,min(1,lower/19))
  knee=((hipx+footx)/2 + (-4 if not back else 0), (245+y+footy)/2 - (lower*.18))
  if seated:
   q=min(1,lower/19);knee=(interp(knee[0],footx-3,q),interp(knee[1],250+y,q))
  jointline(d,[(hipx,245+y),knee,(footx,footy-5)],'#e5ddd5',8)
  d.ellipse(((footx-8)*2,(footy-8)*2,(footx+11)*2,footy*2),fill='#645349',outline=INK,width=3)
 ink=int(t*8)%6;torso,head=ASSETS[view]
 im.alpha_composite(torso[ink],(0,int(y*2)))
 headpiece=head[ink].copy();face=ImageDraw.Draw(headpiece)
 if mouth and not back:
  # Replace the neutral mouth and draw a small number of readable visual shapes.
  mx=141.0;my=133.3
  face.ellipse(((mx-12)*2,(my-5)*2,(mx+12)*2,(my+6)*2),fill=SKIN)
  if mouth<.22:face.line(((mx-6)*2,my*2,(mx+5)*2,my*2),fill='#a16a72',width=3)
  else:
   h=1.5+mouth*3.5;face.ellipse(((mx-5)*2,(my-h)*2,(mx+5)*2,(my+h)*2),fill='#6e4149',outline='#a46b74',width=2)
 if blink>.5 and not back:
  # Closed eyelid retains the existing rounded eye's center and lash direction.
  ex,ey=130,95
  face.rounded_rectangle(((ex-15)*2,(ey-13)*2,(ex+16)*2,(ey+13)*2),radius=7,fill=SKIN)
  face.arc(((ex-12)*2,(ey-5)*2,(ex+12)*2,(ey+7)*2),5,175,fill=INK,width=4)
  face.line(((ex+9)*2,(ey+1)*2,(ex+13)*2,(ey-3)*2),fill=INK,width=3)
 if head_angle:
  stamp_rotated(im,headpiece,(105,152),(105,152+y),1,head_angle)
 else:im.alpha_composite(headpiece,(0,int(y*2)))
 d=ImageDraw.Draw(im)
 for j,sgn in enumerate((-1,1)):
  sx=(86 if j==0 else 124) if back else (101 if j==0 else 106)
  sy=177+y
  if arms is not None: hx,hy=arms[j];hy+=y
  else:
   sw=math.sin(phase*2*math.pi)*sgn*step*.6
   hx=sx+sgn*(11 if back else 0)+sw;hy=229+y-abs(sw)*.18
  elbow=(interp(sx,hx,.48)-3,interp(sy,hy,.55)-4)
  jointline(d,[(sx,sy),elbow,(hx,hy)],CLOTH,9)
  d.ellipse(((hx-6.5)*2,(hy-5.5)*2,(hx+6.5)*2,(hy+5.5)*2),fill=SKIN,outline=INK,width=3)
  d.line(((hx-5)*2,(hy-8)*2,(hx+5)*2,(hy-8)*2),fill='#c9a65d',width=3)
 return im

def place(im,sp,x,ground,scale=1.36,flip=False,angle=0,rotate_test=False):
 if flip:sp=ImageOps.mirror(sp)
 # Rotation is around center: maintain lowest visible point exactly on floor for falls.
 if rotate_test:
  # Rotate about the original sole; lift only as needed to prevent floor penetration.
  ow,oh=sp.size; px,py=210,564; rad=math.radians(angle)
  sp=sp.rotate(angle,Image.Resampling.BICUBIC,expand=True)
  ax=sp.width/2+math.cos(rad)*(px-ow/2)+math.sin(rad)*(py-oh/2)
  ay=sp.height/2-math.sin(rad)*(px-ow/2)+math.cos(rad)*(py-oh/2)
  bbox=sp.getbbox(); lift=max(0,bbox[3]-ay)
  sp=sp.resize((int(sp.width*scale),int(sp.height*scale)),Image.Resampling.LANCZOS)
  im.paste(sp,(int(x*2-ax*scale),int(ground*2-(ay+lift)*scale)),sp)

 else:
  sp=sp.resize((int(sp.width*scale),int(sp.height*scale)),Image.Resampling.LANCZOS)
  im.paste(sp,(int((x-105*scale)*2),int((ground-282*scale)*2)),sp)

def profile_walk_sprite(distance,t):
 """Independent planted feet and heel/toe roll; all local coordinates at 2x."""
 phase=distance/70; root=180+distance;ybob=-2.3*math.sin(phase*4*math.pi)
 im=Image.new('RGBA',(440,640));d=ImageDraw.Draw(im);walk.draw_arm(d,-1,phase,ybob)
 for offset in (.5,0):
  world,lift,stance=walk.foot_position(distance,offset)
  fx=105+(world-root)/1.30; fy=282-lift/1.30
  hip=(105,245+ybob);knee=((hip[0]+fx)/2-3,263+ybob-lift/(3*1.30))
  jointline(d,[hip,knee,(fx,fy-4)],'#e5ddd5',8)
  u=(phase-offset)%1
  angle=interp(-10,12,u*2) if u<.5 else interp(12,-10,(u-.5)*2)
  shoe=Image.new('RGBA',(60,40));sd=ImageDraw.Draw(shoe)
  sd.ellipse((10,8,49,25),fill='#645349',outline=INK,width=3)
  shoe=shoe.rotate(-angle,Image.Resampling.BICUBIC,expand=True)
  box=shoe.getbbox();shoe=shoe.crop(box)
  im.alpha_composite(shoe,(int((fx+1)*2-shoe.width/2),int(fy*2-shoe.height)))
 ink=int(t*8)%6;torso,head=ASSETS['profile'];im.alpha_composite(torso[ink],(0,int(ybob*2)))
 # Small counter-tilt follows the body's vertical rhythm; preserve head/shoulder pivot.
 headangle=-1.5*math.sin(phase*4*math.pi-.35)
 stamp_rotated(im,head[ink],(105,152),(105,152+ybob),1,headangle)
 walk.draw_arm(ImageDraw.Draw(im),1,phase,ybob)
 return im

def stamp_rotated(im, sprite, pivot, target, scale, degrees):
 """Rotate one component around its own joint, preserving its anchor in stage space."""
 ow,oh=sprite.size; rad=math.radians(-degrees)
 part=sprite.rotate(-degrees,Image.Resampling.BICUBIC,expand=True)
 dx=pivot[0]*2-ow/2;dy=pivot[1]*2-oh/2
 ax=part.width/2+math.cos(rad)*dx+math.sin(rad)*dy
 ay=part.height/2-math.sin(rad)*dx+math.cos(rad)*dy
 part=part.resize((int(part.width*scale),int(part.height*scale)),Image.Resampling.LANCZOS)
 im.paste(part,(int(target[0]*2-ax*scale),int(target[1]*2-ay*scale)),part)

def fallen_pose(im,t,u):
 # An authored stagger, brace, hold and get-up; torso and head pivot separately.
 trip=tr(u,1.4,2.55); rise=tr(u,5.2,8.0);q=trip*(1-rise)
 # Head lags slightly on the way down and catches up before impact.
 hq=tr(u,1.6,2.7)*(1-tr(u,5.4,8.1))
 k=int(t*8)%6; torso,head=ASSETS['profile']; scale=1.30
 theta=66*q;rad=math.radians(theta)
 hip=(interp(430,418,q),interp(401,421,q))
 def joint(lx,ly):
  dx=(lx-105)*scale;dy=(ly-245)*scale
  return (hip[0]+dx*math.cos(rad)-dy*math.sin(rad),hip[1]+dx*math.sin(rad)+dy*math.cos(rad))
 d=ImageDraw.Draw(im)
 for i in range(2):
  ankle=(interp(430+i*4,372+i*14,q),interp(449,440-i*3,q))
  knee=(interp(425+i*5,397+i*13,q),interp(425,430-i*8,q))
  jointline(d,[hip,knee,(ankle[0],ankle[1]-4)],'#e5ddd5',8)
  d.ellipse(((ankle[0]-8)*2,(ankle[1]-7)*2,(ankle[0]+10)*2,ankle[1]*2),fill='#645349',outline=INK,width=3)
 stamp_rotated(im,torso[k],(105,245),hip,scale,theta)
 neck=joint(105,152)
 fallhead=head[k].copy()
 if q>.2:
  d=ImageDraw.Draw(fallhead);mx,my=141,133
  d.rounded_rectangle(((mx-12)*2,(my-5)*2,(mx+12)*2,(my+6)*2),radius=4,fill=SKIN)
  d.ellipse(((mx-4)*2,(my-4)*2,(mx+4)*2,(my+4)*2),fill='#6e4149',outline='#a46b74',width=2)
 stamp_rotated(im,fallhead,(105,152),neck,scale,50*hq)
 shoulder=joint(105,177)
 # Forward arm reaches toward the floor before impact; separate elbow bend.
 brace=trip*(1-tr(u,7.0,8.0)); hand=(interp(436,535,brace),interp(382,442,brace))
 # Stop support hand stretching beyond plausible upper- and forearm reach.
 dx,dy=hand[0]-shoulder[0],hand[1]-shoulder[1];length=math.hypot(dx,dy);limit=86
 if length>limit:hand=(shoulder[0]+dx*limit/length,shoulder[1]+dy*limit/length)
 elbow=(interp(shoulder[0],hand[0],.50)-4,interp(shoulder[1],hand[1],.55)-8)
 d=ImageDraw.Draw(im);jointline(d,[shoulder,elbow,hand],CLOTH,9)
 d.ellipse(((hand[0]-8)*2,(hand[1]-6)*2,(hand[0]+8)*2,(hand[1]+6)*2),fill=SKIN,outline=INK,width=3)


def chair(c,x,ground):
 # Side-on chair, seat aligned with the lowered pelvis; back stays visible to left.
 seat=ground-22
 c.rect((x-62,seat-72,x-50,seat+5),'#c9b29e','#725d50',2,4)
 c.line([(x-54,seat+2),(x-60,ground)],'#725d50',5);c.line([(x+23,seat+2),(x+29,ground)],'#725d50',5)
 c.rect((x-59,seat-4,x+27,seat+4),'#a58a75','#725d50',2,3)
def cup(c,x,y):
 c.rect((x-10,y-13,x+10,y+5),'#e6ad67',INK,2,4);c.ellipse((x+7,y-10,x+15,y-1),None,INK,2);c.line([(x-8,y-13),(x+8,y-13)],'#fff3d9',1)
def ball(c,x,y):
 c.ellipse((x-11,y-11,x+11,y+11),'#c57862',INK,2);c.line([(x-6,y-4),(x+5,y+5)],'#edc4a9',1)
def background(scene,i):
 im=Image.new('RGB',(W,H),'#efeae3');c=Canvas(im)
 c.rect((0,400,960,540),'#ded6ca');c.line([(0,400),(960,400)],'#c7b9aa',1)
 c.rect((35,25,925,91),'#fbfaf6','#dfd8cd',1,12)
 c.text((53,35),'MITU  /  ACTION STUDY  ·  SILENT',FS,'#788078')
 c.text((53,57),f'{scene+1:02d}  /  {SCENES[scene]}',FT,INK)
 c.line([(70,449),(890,449)],'#afa699',1)
 c.rect((0,537,960,540),'#d5d0c9');c.rect((0,537,960*(i+1)/N,540),'#a37f77')
 return im,c

def draw_frame(i):
 t=i/FPS; sc=min(11,int(t//10));u=t-sc*10
 im,c=background(sc,i);x=470;ground=449;scale=1.36;view='profile';phase=0;step=0;low=0;arms=None;mouth=0;angle=0;feet=None;profile_walk=False;head_angle=0;blink=0
 if sc==0:
  dist=walk.motion_distance(u);x=180+dist;phase=dist/70;scale=1.30;profile_walk=True
 elif sc==1:
  view='back';a=tr(u,.8,8.8);x=480;scale=interp(1.18,.82,a);ground=interp(455,405,a);distance=50*a;phase=distance/(50/6);step=5
  # Hold each planted foot at a fixed floor location while the body recedes.
  def backfoot(offset,lx):
   stride=50/3; v=distance/stride-offset;k=math.floor(v);q=v-k
   fy=455-(k+offset)*stride-stride/2
   if q>=.5:
    z=(q-.5)*2;fy-=stride*ease(z)+12*math.sin(math.pi*z)
    lx+= (2 if offset==0 else -2)*math.sin(math.pi*z)
   return (lx,282+(fy-ground)/scale)
  feet=[backfoot(0,94),backfoot(.5,116)]
 elif sc in (2,10):
  x=440; cycles=math.sin(u*8)+.5*math.sin(u*13); active=(.7<u<3.3 or 4.5<u<7.9);mouth=max(.05,min(1,(cycles+1.5)/2.7)) if active else 0
  head_angle=2.4*math.sin(u*1.7)*(1 if active else .35);blink=1 if any(abs(u-b)<.09 for b in (2.9,6.4,8.7)) else 0
  g=tr(u,1.0,1.8)*(1-tr(u,3.1,3.7))+tr(u,5.0,5.9)*(1-tr(u,7.8,8.6))
  if sc==10:
   g=tr(u,.8,2.0)*(1-tr(u,2.8,3.6))+.7*tr(u,5.8,6.7)*(1-tr(u,7.6,8.8))
   head_angle+=1.8*tr(u,3.2,4.2)*(1-tr(u,4.8,5.8))
  arms=[(98,229),(interp(110,148,g),interp(229,198,g))]
 elif sc==3:
  chair(c,480,ground);x=476;q=tr(u,1.1,2.7)*(1-tr(u,7.4,9.0));low=19*q; arms=[(97,229),(interp(110,135,q),interp(229,222,q))]
 elif sc==4:
  x=410; c.rect((495,383,635,391),'#a58a75',INK,2,3);c.line([(510,391),(504,449)],'#725d50',5);c.line([(620,391),(626,449)],'#725d50',5)
  g=tr(u,1.5,3.0)*(1-.6*tr(u,3.5,4.6)+.6*tr(u,5.8,6.6))*(1-tr(u,7.1,8.3));hx=interp(110,166,g);hy=interp(229,232,g);arms=[(98,229),(hx,hy)]
  handx=x+(hx-105)*scale;handy=ground+(hy-282)*scale;pick=tr(u,3.0,3.5)*(1-tr(u,6.7,7.1)); cup(c,interp(499,handx+6,pick),interp(383,handy-3,pick))
 elif sc==5:
  x=390;pull=tr(u,1.1,2.2);release=tr(u,2.5,3.0);reset=tr(u,4,5)
  hx=interp(interp(112,72,pull),170,release);hx=interp(hx,110,reset);hy=interp(226,205,pull);arms=[(98,229),(hx,hy)]
  bx=x+(hx-105)*scale+6;by=ground+(hy-282)*scale
  q=max(0,min(1,(u-3.0)/3.0)); rx=x+(170-105)*scale+6; ry=ground+(205-282)*scale
  ball(c, bx if u<3.0 else interp(rx,800,q), by if u<3.0 else interp(ry,438,q)-180*q*(1-q))
 elif sc==6:
  x=585;anticip=tr(u,1.5,2.4);catch=tr(u,4.2,4.6);absorb=tr(u,4.6,5.2);hx=interp(110,164,anticip)-20*absorb;hy=interp(229,208,anticip)+12*absorb;arms=[(98,229),(hx,hy)]
  handx=x+(hx-105)*scale+7;handy=ground+(hy-282)*scale
  q=tr(u,.7,4.5);ball(c,interp(880,handx,q),interp(230,handy,q)-45*math.sin(math.pi*q))
 elif sc==7:
  scale=1.05;ground=449
  crouch=tr(u,1.3,2.1)*(1-tr(u,2.2,2.55));jump=0
  if 2.5<=u<=4.5:
   z=(u-2.5)/2; jump=280*z*(1-z)
  land=tr(u,4.45,4.7)*(1-tr(u,4.7,5.4));low=23*(crouch+land);ground-=jump
  arms=[(interp(97,75,min(1,jump/35)),interp(229,166,min(1,jump/35))),(interp(110,155,min(1,jump/35)),interp(229,162,min(1,jump/35)))]
 elif sc==8:
  fall=tr(u,1.5,2.8);recover=tr(u,6.2,8.5);angle=-75*fall*(1-recover);x=interp(435,485,fall*(1-recover));arms=[(96,229),(interp(110,153,fall),interp(229,192,fall))]
 elif sc==9:
  c.line([(545,445),(545,160)],'#796656',7);c.line([(620,445),(620,160)],'#796656',7)
  for yy in range(180,446,32):c.line([(545,yy),(620,yy)],'#a3866c',5)
  climb=tr(u,1.5,7.8);x=555;scale=1.05;ground=449-85*climb;phase=u*1.15
  # Each contacting hand/foot stays on its rung; alternate transfers between rungs.
  p=3*tr(u,1.5,7.8); k=min(2,int(p)); q=p-k
  def rung(start,offset):
   return start-32*k-32*tr(q,offset,offset+.38)
  fy0=rung(436,0);fy1=rung(436,.52);hy0=rung(340,.52);hy1=rung(340,0)
  feet=[(105+(555-x)/scale,282+(fy0-ground)/scale),(105+(574-x)/scale,282+(fy1-ground)/scale)]
  arms=[(105+(559-x)/scale,282+(hy0-ground)/scale),(105+(582-x)/scale,282+(hy1-ground)/scale)]

 else:
  a=tr(u,.5,5.1);x=interp(180,480,a);phase=(x-180)/70;scale=1.30;profile_walk=u<5.1;chair(c,515,ground);q=tr(u,6.2,7.8);x=interp(x,510,q);low=19*q
 if sc==8:
  fallen_pose(im,t,u)
 else:
  sp=profile_walk_sprite(x-180,t) if profile_walk else person(t,view,phase,step,low,arms,mouth,feet,seated=(sc in (3,11)),head_angle=head_angle,blink=blink)
  if sc==7:
   squash=1-.07*min(1,low/20)+.035*min(1,jump/35)
   # Stretch about the sole instead of shifting the entire character off its baseline.
   layer=sp.resize((sp.width,int(sp.height*squash)),Image.Resampling.LANCZOS)
   altered=Image.new('RGBA',sp.size);altered.alpha_composite(layer,(0,int(282*2*(1-squash))));sp=altered
  place(im,sp,x,ground,scale)
 c=Canvas(im);c.text((55,492),'POSE  /  TIMING  /  WEIGHT  /  CONTACT',FS,'#6b786f')
 c.text((55,513),'Original procedural animation test  ·  24 fps  ·  no dialogue audio',FS,'#76766f')
 # Quick fade only at scene boundaries.
 fade=min(tr(u,0,.18),tr(10-u,0,.18))
 if fade<.999:im=Image.blend(Image.new('RGB',(W,H),'#efeae3'),im,fade)
 return im

def main():
 global ASSETS
 ASSETS=assets();OUT.parent.mkdir(parents=True,exist_ok=True)
 exe=imageio_ffmpeg.get_ffmpeg_exe();cmd=[exe,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for i in range(N):
   p.stdin.write(draw_frame(i).tobytes())
   if i%240==0:print(f'{i}/{N} frames',flush=True)
  p.stdin.close()
  if p.wait():raise RuntimeError('encode failed')
 except BaseException:p.kill();raise
 print('Created',OUT,flush=True)
if __name__=='__main__':main()
