"""Original flat shape-first character profile construction. No outline boil.
Keep head, torso, limbs separated; profile mouths sit on face edge. Not final model sheets.
"""
from pathlib import Path
from io import BytesIO
import sys,math,xml.etree.ElementTree as ET,subprocess
from PIL import Image,ImageDraw,ImageFont
import cairosvg,imageio_ffmpeg
sys.path.insert(0,str(Path(__file__).parent))
import editorial_family_cast as art
import build_walk_cycle_test as walk
from build_turnaround_study import angled_body, xform_head
INK='#38353a'; WHITE='#fffdf9'; O=Path('approvals/animation_tests');O.mkdir(parents=True,exist_ok=True)
D=2; SCALE=1.22

def shape_head(n,view='profile',mouth='closed'):
 d=art.cast[n];skin=d['skin'];hair=d['hair'];cloth=d['clothes'];trim=d['detail']
 if view=='back':return xform_head(n,'back')
 # Distinct, softly geometric silhouettes; tiny rounded bridge rather than realistic anatomy.
 outlines={
 'mitu':'M70 46 Q70 23 93 23 L124 23 Q145 23 145 45 L145 64 Q145 70 150 72 Q154 75 150 78 L146 79 L145 97 Q142 115 123 118 L105 119 Q78 118 73 99 Q69 84 70 46 Z',
 'amena':'M66 70 C66 43 81 24 105 24 C129 24 146 42 146 66 Q147 71 151 73 Q155 76 150 79 L146 80 C144 104 130 119 106 120 C82 120 66 100 66 70 Z',
 'anwar':'M67 49 Q67 26 87 24 L128 24 Q146 24 147 43 L147 65 Q147 70 151 73 Q155 76 151 79 L147 81 L147 101 Q147 117 129 119 L86 119 Q67 119 67 99 Z',
 'karim':'M76 39 Q79 22 105 22 Q130 22 139 39 Q145 50 145 66 Q145 71 149 73 Q153 76 149 79 L145 80 Q142 106 128 117 Q117 124 105 121 Q86 119 78 103 Q69 84 71 63 Q72 48 76 39 Z'}
 bun=f'<ellipse cx="69" cy="87" rx="13" ry="16" fill="{hair}" stroke="{INK}" stroke-width="1.8"/>' if n in ('mitu','amena') else ''
 if n=='mitu':
  crown=f'<path d="M70 64 L70 47 Q70 22 94 22 L123 22 Q146 22 146 48 L146 55 Q134 53 124 45 Q121 43 115 46 Q100 54 88 55 Q82 56 82 64Z" fill="{hair}" stroke="{INK}" stroke-width="1.7"/>'
 elif n=='amena':
  crown=f'<path d="M65 63 Q63 35 84 23 Q106 13 129 25 Q146 35 147 57 Q132 51 118 39 Q111 34 103 36 Q82 38 65 63Z" fill="{cloth}" stroke="{INK}" stroke-width="1.8"/><path d="M69 58 Q89 36 105 34 Q114 32 122 39 Q133 49 144 53" fill="none" stroke="{trim}" stroke-width="2"/>'
 elif n=='anwar':
  crown=f'<path d="M67 63 V47 Q67 23 89 22 L127 22 Q147 23 147 48 L147 54 Q129 50 117 44 Q104 51 84 54 Q81 60 80 64Z" fill="{hair}" stroke="{INK}" stroke-width="1.7"/>'
 else:
  crown=f'<path d="M72 58 Q72 35 84 25 Q95 16 106 23 Q119 18 130 26 Q142 34 143 53 Q132 51 125 43 Q119 37 112 40 Q105 35 98 40 Q86 40 81 57Z" fill="{hair}" stroke="{INK}" stroke-width="1.7"/>'
 ear=f'<ellipse cx="79" cy="73" rx="7.4" ry="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/><path d="M78 70 q-2 3 0 6" fill="none" stroke="#a47765" stroke-width="1.1"/>'
 if n in ('mitu','amena'):ear+=f'<circle cx="78" cy="82" r="2.3" fill="#d2ad6a" stroke="{INK}" stroke-width=".6"/>'
 eye_x={'mitu':124,'amena':121,'anwar':122,'karim':122}[n];eye_r={'mitu':8.8,'amena':8.2,'anwar':7.5,'karim':7.8}[n]
 eye=f'<circle cx="{eye_x}" cy="68" r="{eye_r}" fill="{WHITE}" stroke="{INK}" stroke-width="1.7"/><circle cx="{eye_x+1}" cy="68" r="{eye_r*.42}" fill="#24211f"/><path d="M{eye_x-eye_r*.8} 62 Q{eye_x} 57 {eye_x+eye_r*.8} 62" fill="none" stroke="{INK}" stroke-width="1.15"/>'
 if n in ('mitu','amena'):eye+=f'<path d="M{eye_x+6} 62 q2 -2 2 -4 M{eye_x+8} 64 q2 -1 3 -4" fill="none" stroke="{INK}" stroke-width="1.05"/>'
 brow=f'<path d="M{eye_x-9} 54 Q{eye_x} 50 {eye_x+8} 54" stroke="{INK}" stroke-width="2" stroke-linecap="round" fill="none"/>'
 # Profile mouth is positioned against the face edge, not in the cheek.
 if mouth=='open':mouthsvg=f'<path d="M137 96 Q141 92 146 94 Q148 98 145 100 Q141 101 137 98Z" fill="#6e4149" stroke="#a16a72" stroke-width="1.2"/>'
 else:
  mc='#ae7079' if n in ('mitu','amena') else INK
  mouthsvg=f'<path d="M136 97 Q141 99 146 97" fill="none" stroke="{mc}" stroke-width="2" stroke-linecap="round"/>'
 extra=''
 if n=='anwar':extra=f'<path d="M131 91 Q138 88 146 90 Q142 94 135 93Z" fill="{INK}"/>'
 if n=='karim':extra=f'<g fill="none" stroke="{INK}" stroke-width="2"><circle cx="122" cy="68" r="12"/><path d="M110 67 L88 64"/></g>'
 if n in ('amena','karim'):extra+=f'<path d="M105 49 q7 -2 13 0 M103 85 q7 3 12 1" fill="none" stroke="#986d60" stroke-width="1" stroke-linecap="round"/>'
 body=bun+f'<path d="{outlines[n]}" fill="{skin}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'+crown+ear+brow+eye+mouthsvg+extra
 return f'<g transform="translate(105 149) scale(1.35) translate(-105 -120)">{body}</g>'

def svg_img(fragment):
 doc=f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="320" viewBox="0 -15 220 320">{art.svg_defs()}{fragment}</svg>'
 return Image.open(BytesIO(cairosvg.svg2png(bytestring=doc.encode(),output_width=440,output_height=640))).convert('RGBA')
def separate(n,v):
 g=ET.fromstring('<svg>'+angled_body(n,v)+'</svg>')[0]
 i=next(i for i,e in enumerate(g) if e.get('fill')==art.cast[n]['clothes'])
 # exactly torso fill / fabric / contour / decoration. NO original arm or leg geometry.
 elements=list(g)[i:i+3]
 # Decoration follows the garment; a thick-stroked path starts an arm and must be excluded.
 for e in list(g)[i+3:]:
  width=float(e.get('stroke-width','0'))
  if width>=10:break
  elements.append(e)
 parts=''.join(ET.tostring(e,encoding='unicode') for e in elements)
 return svg_img(f'<g transform="{g.get("transform")}">{parts}</g>')
LEG={'mitu':'#e5ddd5','amena':art.cast['amena']['skin'],'anwar':'#56636e','karim':'#747c79'}
def make_assets():
 return {(n,v):{'torso':separate(n,v),'head':svg_img(shape_head(n,v)), 'open':svg_img(shape_head(n,v,'open'))} for n in art.cast for v in ('profile','back')}
def line(d,pts,col,w):
 pts=[(int(x*D),int(y*D)) for x,y in pts];d.line(pts,fill=INK,width=(w+3)*D,joint='curve');d.line(pts,fill=col,width=w*D,joint='curve')
 for x,y in pts:
  r=w*D/2;d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def arm(d,n,shoulder,hand):
 sx,sy=shoulder;hx,hy=hand;elbow=((sx+hx)*.5-2,(sy+hy)*.52-2)
 line(d,[shoulder,elbow,hand],art.cast[n]['clothes'],8)
 d.ellipse(((hx-6.3)*D,(hy-5.2)*D,(hx+6.3)*D,(hy+5.2)*D),fill=art.cast[n]['skin'],outline=INK,width=2*D)
 if n in ('mitu','amena'):d.line(((hx-5)*D,(hy-7)*D,(hx+5)*D,(hy-7)*D),fill='#c9a65d',width=2*D)
def sprite(A,n,v,phase=0,move=0,gest=0,mouth=False,sit=0,distance=None):
 im=Image.new('RGBA',(440,640));d=ImageDraw.Draw(im);bob=-1.5*abs(math.sin(phase*math.pi*2))*move;down=17*sit+bob
 # Legs are original pose layers; source garment contains no arms/legs.
 for j,sgn in enumerate((-1,1)):
  hx=(96 if j==0 else 114) if v=='back' else 105
  dx=sgn*math.sin(phase*2*math.pi)*(2 if v=='back' else 12)*move
  lift=max(0,sgn*math.cos(phase*2*math.pi))*(14 if v=='back' else 7)*move
  fx=hx+dx;fy=282-lift
  if distance is not None and v=='profile':
   world,lifted,_=walk.foot_position(distance,.5 if j==0 else 0)
   fx=105+(world-(180+distance))/SCALE;fy=282-lifted/SCALE
  if sit:fx=fx*(1-sit)+(133+j*10)*sit
  knee=((hx+fx)/2,(245+down+fy)/2)
  if sit:knee=(knee[0]*(1-sit)+(fx-3)*sit,knee[1]*(1-sit)+(250+down)*sit)
  line(d,[(hx,245+down),knee,(fx,fy-5)],LEG[n],7)
  d.ellipse(((fx-8)*D,(fy-7)*D,(fx+10)*D,fy*D),fill='#645349',outline=INK,width=3)
 # Rear arms go BEHIND clothing; back-view shoulders sit at outside edges, not on the back.
 if v=='back':
  for side in (-1,1):
   sx=105+side*30;sw=math.sin(phase*2*math.pi)*move
   arm(d,n,(sx,177+down),(105+side*42+2*sw,229+down+side*5*sw))
 else:
  # A single far arm, obscured by the torso when relaxed, never painted over the front.
  arm(d,n,(100,177+down),(102-math.sin(phase*2*math.pi)*move*8,229+down))
 im.alpha_composite(A[(n,v)]['torso'],(0,round(down*D)))
 im.alpha_composite(A[(n,v)]['open' if mouth and v=='profile' else 'head'],(0,round(down*D)))
 if v=='profile':
  d=ImageDraw.Draw(im);sw=math.sin(phase*2*math.pi)*move
  hand=(105+12*sw+45*gest,229+down-31*gest-2*abs(sw))
  arm(d,n,(105,177+down),hand)
 return im

def sheet():
 A=make_assets();W,H=1600,1120;im=Image.new('RGB',(W,H),'#f0ece6');d=ImageDraw.Draw(im)
 font='/usr/share/fonts/truetype/dejavu/';title=ImageFont.truetype(font+'DejaVuSerif.ttf',35);label=ImageFont.truetype(font+'DejaVuSans.ttf',22)
 d.text((30,22),'Shape-first profiles  /  no outline boil',font=title,fill=INK)
 d.text((30,72),'Original SVG construction  ·  separate limbs  ·  working draft, not final turnaround',font=label,fill='#6b796f')
 for r,n in enumerate(art.cast):
  x=30+r*390;d.rounded_rectangle((x,115,x+365,950),18,fill='#fbfaf7',outline='#d5cbbf',width=2)
  d.text((x+18,130),n.upper(),font=label,fill=INK)
  for j,v in enumerate(('profile','back')):
   sp=sprite(A,n,v);s=.59;sp=sp.resize((int(440*s),int(640*s)),Image.Resampling.LANCZOS)
   pos=(int(x+182-105*2*s),int(180+j*455));im.paste(sp,pos,sp)
   d.text((x+18,175+j*455),'SIDE' if j==0 else 'BACK',font=label,fill='#758075')
 im.save('approvals/character_designs/shape_first_profile_back_draft.png')
 return A

def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def lerp(a,b,q):return a+(b-a)*q
def trans(t,a,b):return ease((t-a)/(b-a))
def render_test(i,A,n='mitu'):
 t=i/24;scene=min(4,int(t//6));u=t-scene*6
 W,H=1920,1080;im=Image.new('RGB',(W,H),'#f0ece6');d=ImageDraw.Draw(im)
 def R(v):return tuple(round(x*2) for x in v)
 font='/usr/share/fonts/truetype/dejavu/'
 small=ImageFont.truetype(font+'DejaVuSans.ttf',25);title=ImageFont.truetype(font+'DejaVuSerif.ttf',48)
 d.rectangle(R((0,400,960,540)),fill='#e1d9cf');d.line(R((0,400,960,400)),fill='#cbbfae',width=2)
 d.rounded_rectangle(R((35,25,925,91)),radius=20,fill='#fcfaf7',outline='#d8cec0',width=2)
 d.text((105,66),f'{art.cast[n]["name"]}  /  REBUILT SHAPE RIG  /  NO BOIL',font=small,fill='#748078')
 names=['SIDE WALK','SIDE TALK / ONE VISIBLE NEAR ARM','BACK WALK / ARMS AT SIDES','SIT AND STAND','REACH AND PICK UP']
 d.text((105,108),f'{scene+1:02d} / {names[scene]}',font=title,fill=INK)
 d.line(R((65,449,895,449)),fill='#afa699',width=2)
 x=480;ground=449;view='profile';phase=0;move=0;gest=0;mouth=False;sit=0;distance=None
 if scene==0:
  distance=360*trans(u,.4,5.6);x=180+distance;phase=distance/70;move=1
 elif scene==1:
  gest=trans(u,.7,1.5)*(1-trans(u,4.4,5.4));mouth=(.8<u<4.6 and math.sin(u*8)>.1)
 elif scene==2:
  view='back';phase=u*1.15;move=1;x=480
 elif scene==3:
  sit=trans(u,.8,2.2)*(1-trans(u,4.2,5.5))
  seat=ground-23
  d.rounded_rectangle(R((x-60,seat-72,x-48,seat+5)),radius=8,fill='#c9b29e',outline='#725d50',width=3)
  d.line(R((x-54,seat,x-58,ground)),fill='#725d50',width=9);d.line(R((x+20,seat,x+25,ground)),fill='#725d50',width=9)
  d.rounded_rectangle(R((x-56,seat-4,x+25,seat+4)),radius=5,fill='#a58a75',outline='#725d50',width=3)
 else:
  x=410;gest=trans(u,.7,1.8)*(1-.48*trans(u,2.1,2.9)+.48*trans(u,3.9,4.4))*(1-trans(u,4.8,5.6))
  d.rounded_rectangle(R((460,348,620,356)),radius=4,fill='#a58a75',outline='#725d50',width=3)
  d.line(R((490,356,486,449)),fill='#725d50',width=9);d.line(R((608,356,614,449)),fill='#725d50',width=9)
  hx=x+45*gest*SCALE;hy=ground+(229-31*gest-282)*SCALE
  held=trans(u,1.8,2.1)*(1-trans(u,4.4,4.8));bx=lerp(471,hx+6,held);by=lerp(343,hy-4,held)
  d.rounded_rectangle(R((bx-10,by-13,bx+10,by+5)),radius=5,fill='#e6ad67',outline=INK,width=3)
  d.ellipse(R((bx+7,by-10,bx+15,by-1)),outline=INK,width=3)
 sp=sprite(A,n,view,phase,move,gest,mouth,sit,distance)
 sp=sp.resize((int(sp.width*SCALE),int(sp.height*SCALE)),Image.Resampling.LANCZOS)
 im.paste(sp,(round((x-105*SCALE)*2),round((ground-282*SCALE)*2)),sp)
 d=ImageDraw.Draw(im);d.text((105,1000),'Working rig test  ·  fixed line  ·  silent',font=small,fill='#6b786f')
 fade=min(trans(u,0,.15),trans(6-u,0,.15))
 if fade<1:im=Image.blend(Image.new('RGB',(W,H),'#f0ece6'),im,fade)
 return im

def render():
 A=make_assets();path=O/'shape_rig_cast_test_120s.mp4';exe=imageio_ffmpeg.get_ffmpeg_exe()
 enc=subprocess.Popen([exe,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 try:
  for i in range(2880):
   enc.stdin.write(render_test(i%720,A,('mitu','amena','anwar','karim')[i//720]).tobytes())
   if i%144==0:print(i,'/2880',flush=True)
  enc.stdin.close()
  if enc.wait()!=0:raise RuntimeError('render failed')
 except BaseException:enc.kill();raise
 print('Saved',path,flush=True)
if __name__=='__main__':
 if '--render' in sys.argv:render()
 else:sheet()
