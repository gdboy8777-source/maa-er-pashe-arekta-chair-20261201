"""60-second original, silent 2D character acting/locomotion test, 24 fps.
Uses source SVG character art (not AI imagery); hand-animated procedural posing.
Requires Pillow, CairoSVG and imageio-ffmpeg. Does not use recorded narration.
"""
import math, os, sys, subprocess, xml.etree.ElementTree as ET
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import cairosvg
import imageio_ffmpeg
sys.path.insert(0,str(Path(__file__).parent))
import editorial_family_cast as art

W,H,FPS=960,540,24
DURATION=60
OUT=Path('approvals/animation_tests/family_acting_test_60s.mp4')
FONTS='/usr/share/fonts/truetype/dejavu/'
font_title=ImageFont.truetype(FONTS+'DejaVuSerif.ttf',29)
font_label=ImageFont.truetype(FONTS+'DejaVuSans.ttf',13)
font_small=ImageFont.truetype(FONTS+'DejaVuSans.ttf',12)
font_bold=ImageFont.truetype(FONTS+'DejaVuSans-Bold.ttf',15)
INK='#38353a'; C={k:art.cast[k] for k in art.cast}
CACHED={}; HEADS={}

def render_svg(fragment):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="310" viewBox="0 -15 220 310">{art.svg_defs()}{fragment}</svg>'
    return Image.open(BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=440,output_height=620))).convert('RGBA').resize((220,310),Image.Resampling.LANCZOS)

def prepare():
    for n in C:
        # Extract the original garment drawing and its pressure accents unchanged.
        group=ET.fromstring(art.body(n))[0]
        start=next(i for i,c in enumerate(group) if c.get('fill')==C[n]['clothes'])
        paths=''.join(ET.tostring(x,encoding='unicode') for x in list(group)[start:])
        for f in range(6):
            art.INK_FRAME=f
            g=ET.fromstring(art.body(n))[0]
            idx=next(i for i,c in enumerate(g) if c.get('fill')==C[n]['clothes'])
            paths=''.join(ET.tostring(x,encoding='unicode') for x in list(g)[idx:])
            CACHED[(n,f)]=render_svg(f'<g transform="translate(105 145) scale(.72 .78) translate(-105 -145)">{paths}</g>')
            angle={'mitu':-3,'amena':2,'anwar':0,'karim':-3}[n]
            for mood in ('neutral','concern','sad','warm'):
                fragment=f'<g transform="translate(105 149) rotate({angle}) scale(1.35) translate(-105 -120)">{art.head(n,mood)}</g>'
                HEADS[(n,mood,f)]=render_svg(fragment)
    art.INK_FRAME=0

def sm(x):
    x=max(0,min(1,x));return x*x*(3-2*x)

def mix(a,b,q):return a+(b-a)*q

def line(draw, pts, fill, width):
    draw.line([(int(x),int(y)) for x,y in pts], fill=INK,width=width+4,joint='curve')
    draw.line([(int(x),int(y)) for x,y in pts], fill=fill,width=width,joint='curve')
    for x,y in [pts[0],pts[-1]]:
        r=width/2;draw.ellipse((x-r,y-r,x+r,y+r),fill=fill)

def character(n,t,mood='neutral',state='stand',gesture=0,sit=0):
    # Pose assembly uses fixed-size oval hands and simple, jointed limbs.
    frame=int(t*8)%6
    im=Image.new('RGBA',(220,320),(0,0,0,0)); d=ImageDraw.Draw(im)
    skin=C[n]['skin']; cloth=C[n]['clothes']
    legcol={'mitu':'#e5ddd5','amena':skin,'anwar':'#56636e','karim':'#747c79'}[n]
    bob=0
    if state=='walk':bob=abs(math.sin(t*math.pi*2.0))*2.6
    down=sit*22-bob
    hipy=(238 if n=='amena' else 231)+down-sit*20+15
    feet=[(94,282),(118,282)]
    if state=='walk':
        phase=t*math.pi*2.0
        for i,sgn in enumerate([-1,1]):
            swing=math.sin(phase)*sgn
            hx=94 if i==0 else 118
            feet[i]=(hx+swing*19,282-max(0,swing)*9)
    if sit:
        feet=[(mix(94,80,sit),282),(mix(118,133,sit),282)]
    for i,(fx,fy) in enumerate(feet):
        hx=94 if i==0 else 118
        # Knees shift forward and bend on sitting rather than shrinking legs.
        knee=(mix((hx+fx)/2,fx+9,sit),mix((hipy+fy)/2,hipy+3,sit))
        line(d,[(hx,hipy),knee,(fx,fy-3)],legcol,8)
        d.ellipse((fx-9,fy-7,fx+10,fy+4),fill='#645349',outline=INK,width=2)
    # Arms pivot at shoulders; gestures turn the forearm, not the whole character.
    sw=math.sin(t*math.pi*2.0) if state=='walk' else 0
    for side in (-1,1):
        shoulder=(105+side*27,173+down)
        relax=(105+side*52,233+down)
        gx=105+side*(51+8*gesture);gy=233+down-32*gesture
        if state=='walk':gx+=side*sw*9;gy-=side*sw*8
        elbow=(mix(shoulder[0],gx,.55),mix(shoulder[1],gy,.53)-2)
        line(d,[shoulder,elbow,(gx,gy)],cloth,9)
        if n in ('mitu','amena'):
            x=mix(elbow[0],gx,.83);y=mix(elbow[1],gy,.83)
            d.line((x-5,y-1,x+5,y-1),fill='#c9a65d',width=2)
        d.ellipse((gx-6.5,gy-5.4,gx+6.5,gy+5.4),fill=skin,outline=INK,width=2)
    # Source-code SVG costume and head, shifted together for sitting/breathing.
    torso=CACHED[(n,frame)]
    if sit:
        top=160
        lower=torso.crop((0,top,220,310))
        lower=lower.resize((220,int(150-sit*27)),Image.Resampling.LANCZOS)
        torso_new=Image.new('RGBA',(220,310),(0,0,0,0))
        torso_new.paste(torso.crop((0,0,220,top)),(0,0))
        torso_new.paste(lower,(0,top))
        torso=torso_new
    im.alpha_composite(torso,(0,int(down)))
    im.alpha_composite(HEADS[(n,mood,frame)],(0,int(down)))
    return im

def background(k):
    im=Image.new('RGB',(W,H),'#eeeae4');d=ImageDraw.Draw(im)
    # Deliberately simple neutral stage: original graphic shapes, not a story scene.
    d.rectangle((0,405,W,H),fill='#ded6cb')
    d.line((0,405,W,405),fill='#c4b6a6',width=2)
    d.rounded_rectangle((38,30,922,92),14,fill='#fbfaf6',outline='#dfd8cd',width=2)
    d.text((59,41),'CHARACTER MOVEMENT STUDY',font=font_label,fill='#76807a')
    d.text((59,61),k,font=font_title,fill='#373438')
    d.text((751,48),'60 s  /  SILENT TEST',font=font_small,fill='#778078')
    return im

def label(im,x,y,text):
    d=ImageDraw.Draw(im); box=d.textbbox((0,0),text,font=font_small);w=box[2]+20
    d.rounded_rectangle((x-w/2,y-3,x+w/2,y+19),7,fill='#fbfaf6',outline='#ded8cf')
    d.text((x-w/2+10,y),text,font=font_small,fill='#6a746d')

def place(im,sprite,x,baseline,scale=1.10):
    size=(int(sprite.width*scale),int(sprite.height*scale));sp=sprite.resize(size,Image.Resampling.LANCZOS)
    # local foot anchor is y=282
    im.paste(sp,(int(x-105*scale),int(baseline-282*scale)),sp)

def chair_back(im,x,seat):
    d=ImageDraw.Draw(im);d.rounded_rectangle((x-37,seat-90,x+38,seat-4),10,fill='#c6a990',outline='#6f5d52',width=3)
    d.rounded_rectangle((x-29,seat-79,x+30,seat-26),5,fill='#e4cfc0',outline='#9e8776',width=2)
def chair_front(im,x,seat):
    d=ImageDraw.Draw(im);d.line((x-30,seat+4,x-35,seat+59),fill='#6f5d52',width=6);d.line((x+30,seat+4,x+34,seat+59),fill='#6f5d52',width=6)
    d.rounded_rectangle((x-41,seat-3,x+42,seat+7),4,fill='#a88a75',outline='#6f5d52',width=2)

def draw_frame(i):
    t=i/FPS; scene=min(4,int(t//12)); local=t-scene*12
    titles=['01  /  WALK & WEIGHT','02  /  LISTEN & GESTURE','03  /  SIT & REACT','04  /  REST & WAKE','05  /  EXPRESSIONS & POSES']
    im=background(titles[scene]); d=ImageDraw.Draw(im)
    if scene==0:
        x=mix(150,740,sm(local/10.8))
        d.line((95,450,865,450),fill='#b3aa9e',width=2)
        place(im,character('mitu',t,'neutral','walk'),x,450,1.30)
        label(im,int(x),474,'MITU  ·  WALK CYCLE')
        d.text((64,510),'Front-facing step test  /  timing and floor contact are exploratory',font=font_small,fill='#73766f')
    elif scene==1:
        gesture=sm((math.sin(local*1.65)+1)/2)*.8
        m1='concern' if local<4 else ('sad' if local<7 else 'warm')
        m2='neutral' if local<4 else ('concern' if local<7 else 'warm')
        d.line((180,450,780,450),fill='#b3aa9e',width=2)
        place(im,character('mitu',t,m1,gesture=gesture),330,450,1.28)
        place(im,character('amena',t,m2,gesture=(1-gesture)*.55),630,450,1.28)
        label(im,330,475,'MITU  ·  CONCERN / WARM')
        label(im,630,475,'AMENA  ·  LISTEN / REPLY')
        d.text((64,510),'Gesture and emotion study  /  not dialogue lip-sync',font=font_small,fill='#73766f')
    elif scene==2:
        d.line((170,463,790,463),fill='#b3aa9e',width=2)
        q=sm((local-1.0)/2.0)
        if local>9:q=1-sm((local-9)/1.7)
        chair_back(im,480,425)
        # Draw legs of chair before character; then seat edge after character.
        d=ImageDraw.Draw(im);d.line((450,430,445,465),fill='#6f5d52',width=6);d.line((510,430,515,465),fill='#6f5d52',width=6)
        mood='sad' if local<6 else 'warm'
        place(im,character('amena',t,mood,gesture=.12,sit=q),480,462,1.25)
        d=ImageDraw.Draw(im);d.line((439,425,449,425),fill='#6f5d52',width=3);d.line((511,425,521,425),fill='#6f5d52',width=3)
        label(im,480,482,'AMENA  ·  SIT / STAND')
        d.text((64,510),'Seated pose and transition test  /  chair contact is approximate',font=font_small,fill='#73766f')
    elif scene==3:
        d.rounded_rectangle((182,353,778,418),12,fill='#bb9e87',outline='#6f5d52',width=4)
        d.rounded_rectangle((194,330,765,368),10,fill='#f5f0e8',outline='#a9998d',width=3)
        d.rounded_rectangle((206,309,300,346),10,fill='#dedede',outline='#aa9f95',width=2)
        q=sm((local-.3)/2);rot=mix(62,90,q)
        mood='sad' if local<7 else 'warm'
        person=character('mitu',t,mood,gesture=.1)
        person=person.rotate(rot,expand=True,resample=Image.Resampling.BICUBIC)
        person=person.resize((int(person.width*1.16),int(person.height*1.16)),Image.Resampling.LANCZOS)
        im.paste(person,(int(215+(1-q)*20),int(164+(1-q)*8)),person)
        d=ImageDraw.Draw(im);d.rounded_rectangle((182,391,778,408),4,fill='#b3947e',outline='#6f5d52',width=2)
        d.line((205,408,199,456),fill='#6f5d52',width=8);d.line((755,408,761,456),fill='#6f5d52',width=8)
        label(im,480,473,'MITU  ·  REST / WAKE')
        d.text((64,510),'Reclining pose exploration  /  not a bed-contact animation rig',font=font_small,fill='#73766f')
    else:
        for j,n in enumerate(('mitu','amena','anwar','karim')):
            x=155+j*215
            moods=('neutral','concern','sad','warm')
            mood=moods[min(3,int(local//3))]
            gest=.5+.35*math.sin(local*1.3+j*.9)
            place(im,character(n,t,mood,gesture=gest),x,455,1.05)
            label(im,x,476,n.upper()+'  ·  '+mood.upper())
        d.line((73,456,887,456),fill='#b3aa9e',width=2)
        d.text((64,510),'Expression cycle and individual gestures  /  static head-angle test',font=font_small,fill='#73766f')
    # Each scene fades to a light card, avoiding jump cuts.
    fade=min(sm(local/.3),sm((12-local)/.3))
    if fade<.999:
        im=Image.blend(Image.new('RGB',(W,H),'#eeeae4'),im,fade)
    d=ImageDraw.Draw(im);d.rectangle((0,H-5,W,H),fill='#d5d0c9');d.rectangle((0,H-5,int(W*(i+1)/(FPS*DURATION)),H),fill='#a37f77')
    return im

def main():
    OUT.parent.mkdir(parents=True,exist_ok=True);prepare()
    exe=imageio_ffmpeg.get_ffmpeg_exe()
    command=[exe,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)]
    enc=subprocess.Popen(command,stdin=subprocess.PIPE)
    try:
        for i in range(FPS*DURATION):
            enc.stdin.write(draw_frame(i).tobytes())
            if i%240==0:print(f'{i/(FPS*DURATION)*100:.0f}% completed',flush=True)
        enc.stdin.close()
        if enc.wait()!=0:raise RuntimeError('ffmpeg encode failed')
    except BaseException:
        enc.kill();raise
    print(f'Wrote {OUT} ({OUT.stat().st_size} bytes)',flush=True)
if __name__=='__main__':main()
