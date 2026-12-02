"""Mitu right-profile contact-locked walk-cycle test. 24 fps, 10 seconds, no audio.
SVG-derived, intentionally a rough animation approval test, not a story shot.
"""
from pathlib import Path
from io import BytesIO
import math,sys,subprocess,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
import cairosvg,imageio_ffmpeg
sys.path.insert(0,str(Path(__file__).parent))
import editorial_family_cast as art
from build_turnaround_study import angled_body,xform_head

FPS=24; DUR=10; W=960; H=540; SCALE=1.30; D=2
INK='#38353a'; SKIN=art.cast['mitu']['skin']; CLOTH=art.cast['mitu']['clothes']
FONT='/usr/share/fonts/truetype/dejavu/'
TITLE=ImageFont.truetype(FONT+'DejaVuSerif.ttf',28)
SMALL=ImageFont.truetype(FONT+'DejaVuSans.ttf',13)
OUT=Path('approvals/animation_tests/mitu_walk_cycle_test.mp4')

def svg_image(fragment):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="320" viewBox="0 -15 220 320">{art.svg_defs()}{fragment}</svg>'
 return Image.open(BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=440,output_height=640))).convert('RGBA')

def assets():
 torsos=[];heads=[]
 for frame in range(6):
  art.INK_FRAME=frame
  g=ET.fromstring('<svg>'+angled_body('mitu','profile')+'</svg>')[0]
  k=next(i for i,e in enumerate(g) if e.get('fill')==CLOTH)
  pieces=''.join(ET.tostring(e,encoding='unicode') for e in list(g)[k:k+4])
  garment_ink=art.pressure_arc((134,164),(137,205),(140,246),seed='profile-garment',base=1.85,extra=.55)
  torso=svg_image(f'<g transform="{g.get("transform")}">{pieces}{garment_ink}</g>')
  head_ink=art.pressure_arc((70,65),(62,37),(80,23),seed='profile-hair-a',base=1.9,extra=.55)+art.pressure_arc((80,23),(99,12),(119,20),seed='profile-hair-b',base=1.9,extra=.55)
  head=svg_image(xform_head('mitu','profile')+f'<g transform="translate(105 149) scale(1.35) translate(-105 -120)"><g transform="translate(105 0) scale(.98 1) translate(-105 0)">{head_ink}</g></g>')
  torsos.append(torso);heads.append(head)
 art.INK_FRAME=0
 return torsos,heads

def ease(t):
 t=max(0,min(1,t));return t*t*(3-2*t)

def motion_distance(t):
 # One-second holds at both ends; half-second speed ramps avoid a sudden start/stop.
 t=max(0,min(8,t-1)); ramp=.5; vmax=560/(8-ramp)
 if t<ramp:return vmax*t*t/(2*ramp)
 if t>8-ramp:
  u=8-t;return 560-vmax*u*u/(2*ramp)
 return vmax*(t-ramp/2)

def foot_position(distance,offset):
 # Alternating half-cycle contact. During stance world X is invariant.
 half_step=35.0
 phase=distance/(2*half_step)-offset
 k=math.floor(phase);u=phase-k
 contact=180 + (k+offset)*2*half_step + half_step/2
 if u<.5: return contact,0.0,True
 q=(u-.5)*2
 return contact+2*half_step*ease(q), 10*math.sin(math.pi*q),False

def line(d,points,col,w):
 ps=[(int(x*D),int(y*D)) for x,y in points]
 d.line(ps,fill=INK,width=(w+3)*D,joint='curve')
 d.line(ps,fill=col,width=w*D,joint='curve')
 for x,y in ps:
  r=w*D/2;d.ellipse((x-r,y-r,x+r,y+r),fill=col)

def draw_arm(draw,side,phase,body_y):
 # Counter-swing each arm independently about the shoulder.
 sw=math.sin(phase*2*math.pi)*side
 sx=102+(side*3);sy=173+body_y
 hx=102+sw*10+side*2;hy=229+body_y-abs(sw)*2
 elbow=(101+sw*5+side*2,200+body_y)
 line(draw,[(sx,sy),elbow,(hx,hy)],CLOTH,9)
 draw.ellipse(((hx-6.5)*D,(hy-5.5)*D,(hx+6.5)*D,(hy+5.5)*D),fill=SKIN,outline=INK,width=2*D)
 draw.line(((hx-5)*D,(hy-8)*D,(hx+5)*D,(hy-8)*D),fill='#c9a65d',width=2*D)

def sprite(distance,torso,head):
 root=180+distance;phase=distance/70
 ybob=-2.3*math.sin(phase*4*math.pi)
 im=Image.new('RGBA',(440,640),(0,0,0,0));d=ImageDraw.Draw(im)
 # Far hand/leg first; near hand later. Both soles get exact world-foot contacts.
 draw_arm(d,-1,phase,ybob)
 for offset in (.5,0):
  world,lift,stance=foot_position(distance,offset)
  footx=105+(world-root)/SCALE;footy=282-lift/SCALE
  hip=(105,245+ybob);knee=((hip[0]+footx)/2-3,263+ybob-lift/(3*SCALE))
  line(d,[hip,knee,(footx,footy-4)],'#e5ddd5',8)
  d.ellipse(((footx-8)*D,(footy-8)*D,(footx+11)*D,footy*D),fill='#645349',outline=INK,width=2*D)
 # Light body translation for weight transfer; the feet are unaffected.
 im.alpha_composite(torso,(0,int(round(ybob*D))))
 im.alpha_composite(head,(0,int(round(ybob*D))))
 draw_arm(ImageDraw.Draw(im),1,phase,ybob)
 return im

def frame(i,torso,head):
 t=i/FPS;dist=motion_distance(t);root=180+dist
 im=Image.new('RGB',(W,H),'#efebe5');d=ImageDraw.Draw(im)
 d.rectangle((0,402,W,H),fill='#ded6cb');d.line((0,402,W,402),fill='#c6b9a9',width=2)
 d.rounded_rectangle((38,28,922,96),14,fill='#fbfaf6',outline='#dfd8cd',width=2)
 d.text((58,39),'CHARACTER MOVEMENT STUDY  /  SILENT',font=SMALL,fill='#778078')
 d.text((58,61),'Mitu  /  side-view walk cycle',font=TITLE,fill=INK)
 d.line((62,449,898,449),fill='#b3aa9e',width=2)
 # Subtle floor shadow is not part of the outline or the foot-contact geometry.
 d.ellipse((root-38,445,root+40,453),fill='#cec5ba')
 ink_frame=(i//3)%6
 sp=sprite(dist,torso[ink_frame],head[ink_frame]).resize((int(220*SCALE),int(320*SCALE)),Image.Resampling.LANCZOS)
 im.paste(sp,(int(root-105*SCALE),int(449-282*SCALE)),sp)
 d=ImageDraw.Draw(im)
 d.text((60,486),'CONTACT  /  DOWN  /  PASSING  /  UP',font=SMALL,fill='#66746b')
 d.text((60,509),'Right-profile test  ·  24 fps  ·  contact-locked feet  ·  no dialogue',font=SMALL,fill='#73766f')
 d.rectangle((0,H-4,W,H),fill='#d5d0c9');d.rectangle((0,H-4,int(W*(i+1)/(FPS*DUR)),H),fill='#a37f77')
 return im

def main():
 OUT.parent.mkdir(parents=True,exist_ok=True);torso,head=assets()
 exe=imageio_ffmpeg.get_ffmpeg_exe()
 p=subprocess.Popen([exe,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE)
 try:
  for i in range(FPS*DUR):
   p.stdin.write(frame(i,torso,head).tobytes())
   if i%48==0:print(f'{i}/{FPS*DUR} frames',flush=True)
  p.stdin.close()
  if p.wait()!=0:raise RuntimeError('encode failed')
 except BaseException:p.kill();raise
 print('Created',OUT,flush=True)
if __name__=='__main__':main()
