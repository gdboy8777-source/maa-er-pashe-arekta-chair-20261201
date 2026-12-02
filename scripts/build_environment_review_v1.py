"""Code-authored flat SVG environment approval pack. No video rendering.
Uses the pinned public asset-library submodule; no legacy film sprites.
"""
from pathlib import Path
import sys,math,json,re,base64,hashlib,zipfile
from io import BytesIO
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'vendor/reference-assets'
sys.path.insert(0,str(LIB/'src'))
from animation import actor,POSES
from models import fragment,doc,C,ORDER
import presentation as B
from PIL import Image,ImageDraw,ImageFont
import cairosvg
from reportlab.pdfgen import canvas
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
O=ROOT/'approvals/environment_review_v1'
for d in ['svg','backgrounds','previews']:(O/d).mkdir(parents=True,exist_ok=True)
INK='#655f53';DARK='#332f30';W=1920;H=1080
fontdata=(LIB/'assets/fonts/NotoSansBengali.ttf').read_bytes();hbfont=hb.Font(hb.Face(fontdata));hb.ot_font_set_funcs(hbfont)
tt=TTFont(BytesIO(fontdata));gs=tt.getGlyphSet();gn=tt.getGlyphOrder();UPM=tt['head'].unitsPerEm

def path(d,f='none',s=INK,w=3):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def rect(x,y,w,h,f,r=0,s=INK,sw=3):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def ell(x,y,rx,ry,f,s=INK,w=3):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def line(x,y,a,b,c=INK,w=3):return path(f'M{x} {y}L{a} {b}','none',c,w)
def poly(p,f,s=INK,w=3):return path('M'+' L'.join(f'{x} {y}' for x,y in p)+'Z',f,s,w)
def group(s,x=0,y=0,k=1):return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'
def label(text,x,y,size=32,col=DARK,center=False):
 buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties();hb.shape(hbfont,buf)
 scale=size/UPM;adv=sum(p.x_advance for p in buf.glyph_positions);x-=adv*scale/2 if center else 0
 out='';xx=0
 for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
  pen=SVGPathPen(gs);gs[gn[info.codepoint]].draw(pen)
  out+=f'<g transform="translate({xx+pos.x_offset} {pos.y_offset})"><path d="{pen.getCommands()}"/></g>';xx+=pos.x_advance
 return f'<g fill="{col}" stroke="none" transform="translate({x} {y}) scale({scale} {-scale})">{out}</g>'
def svg(layers):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">'+''.join(f'<g id="{k}">{v}</g>' for k,v in layers.items())+'</svg>'
def palette(night=False):
 return dict(wall='#ddd5bf' if not night else '#778589',trim='#b9c4ad' if not night else '#5d747b',floor='#cfbda0' if not night else '#77766f',sky='#dce5d7' if not night else '#344b5a',leaf='#83956c' if not night else '#536f64',wood='#ac8460' if not night else '#796e60',light='#f5eedc' if not night else '#e2c889')
def floor(y=815,col='#cbbb9d',inside=True):
 s=rect(0,y,1920,1080-y,col,0,'none')
 if inside:
  s+=line(0,y,1920,y,'#a3947e',4)
  for xx in [-800,-100,600,1300,2000,2700]:s+=line(960+(xx-960)*.33,y,xx,1080,'#b5a88f',2)
  s+=path(f'M0 {y+115}Q960 {y+85}1920 {y+115}','none','#b5a88f',2)
 return s

def window(x,y,w=260,h=330,night=False,curtain=False):
 p=palette(night);s=rect(x-12,y-12,w+24,h+24,p['wood'],9)+rect(x,y,w,h,p['sky'],4)
 s+=ell(x+w*.7,y+h*.28,22,22,'#f1e5b9' if night else '#faf2d6','none')
 s+=path(f'M{x} {y+h*.73}Q{x+w*.18} {y+h*.5} {x+w*.4} {y+h*.78}Q{x+w*.7} {y+h*.55} {x+w} {y+h*.77}L{x+w} {y+h}H{x}Z',p['leaf'],'none')
 for a in [.25,.5,.75]:s+=line(x+w*a,y+4,x+w*a,y+h-4,'#77827a',5)
 s+=line(x,y+h*.5,x+w,y+h*.5,'#77827a',5)+rect(x-22,y+h, w+44,16,p['wood'],4)
 if curtain:
  s+=line(x-35,y-28,x+w+35,y-28,DARK,6)
  s+=path(f'M{x-28} {y-20}H{x+56}Q{x+42} {y+h*.5} {x+14} {y+h-20}L{x-22} {y+h-28}Z','#b7b29a')
  s+=path(f'M{x+w-56} {y-20}H{x+w+28}L{x+w+22} {y+h-28}L{x+w-14} {y+h-20}Q{x+w-42} {y+h*.5} {x+w-56} {y-20}Z','#b7b29a')
 return s

def door(x,y,w=240,h=580,open=True,night=False):
 p=palette(night);s=rect(x-16,y-16,w+32,h+24,p['wood'],8)+rect(x,y,w,h,'#6c776b' if open else p['wood'],4)
 if open:s+=poly([(x,y+4),(x+w*.45,y+26),(x+w*.45,y+h-5),(x,y+h)],'#b49671')+line(x+w*.39,y+190,x+w*.39,y+230,DARK,5)
 else:
  for yy in [y+35,y+h*.52]:s+=rect(x+24,yy,w-48,h*.37,'none',5,'#856d53',3)
  s+=ell(x+w-28,y+h*.53,5,7,'#d2bb7e')
 return s+rect(x-27,y+h,w+54,18,'#a79981',4)

def plant(x,y,k=1,night=False):
 p=palette(night);s=''
 for dx,dy in [(-35,-140),(30,-185),(-55,-210),(65,-120),(0,-245)]:
  s+=path(f'M0-20Q{dx*.4}-90 {dx} {dy}','none','#728060',5)
  s+=path(f'M{dx} {dy}q-55-32-28-70q65 15 28 70Z',p['leaf'])
 s+=path('M-49-55Q0-40 49-55L35 10Q0 27-35 10Z','#b87856')+ell(0,-55,49,11,'#ce9d72')
 return group(s,x,y,k)

def chair(x,y,k=1,empty=True):
 s=path('M-73-258Q0-280 73-258L69-115H-69Z','#bb9870')
 for xx in [-40,-14,14,40]:s+=line(xx,-242,xx,-134,'#876b51',5)
 s+=rect(-84,-116,168,27,'#a67f5a',8)+line(-65,-90,-74,0,'#866c53',12)+line(64,-90,76,0,'#866c53',12)
 return group(s,x,y,k)

def stool(x,y,k=1):return group(ell(0,-90,68,19,'#b7936a')+line(-43,-77,-53,0,'#8b7158',10)+line(43,-77,53,0,'#8b7158',10)+line(-43,-25,43,-25,'#8b7158',6),x,y,k)
def table(x,y,w=400,h=220,col='#a98660'):
 return line(x-w*.4,y-h+28,x-w*.42,y,INK,14)+line(x+w*.4,y-h+28,x+w*.42,y,INK,14)+rect(x-w/2,y-h,w,35,col,10)+line(x-w*.4,y-60,x+w*.4,y-60,'#937858',8)
def cup(x,y,k=1,blue=False,crack=False):
 col='#83aeb6' if blue else ('#d7b16c' if crack else '#e6dcc0')
 s=path('M23-38Q57-41 48-13Q42-1 26-10','none',INK,5)
 s+=path('M-27-44Q0-37 27-44L24-5Q0 8-24-5Z',col)+ell(0,-44,27,7,'#eee0bc' if not blue else '#bed4d2')+ell(0,-44,20,3,'#7f654b','none')
 if crack:s+=path('M-8-35L-3-25L-9-18L-3-8','none','#78664b',2)
 return group(s,x,y,k)
def kettle(x,y,k=1):
 return group(path('M-22-55Q-57-77-49-19','none',INK,7)+path('M-34-44Q-41 5-16 12H26Q52 0 40-44Z','#9aaba6')+path('M38-22L67-59L74-54L54-4Z','#9aaba6')+ell(4,-45,36,8,'#c0cbc1')+ell(4,-58,9,7,'#887457'),x,y,k)
def photo(x,y,w=180,h=235,new=False,garland=False):
 s=rect(x,y,w,h,'#9d7655' if not new else '#b0804c',8,DARK,4)+rect(x+12,y+12,w-24,h-24,'#dbd3bc',3)
 # The recognisable portrait uses the locked Anwar head/wardrobe, not a substitute face.
 f=fragment('anwar','front','smile');f=re.sub(r'id="([^"]+)"',r'id="portrait-\1"',f);f=re.sub(r'url\(#([^\)]+)\)',r'url(#portrait-\1)',f)
 s+=f'<svg x="{x+20}" y="{y+20}" width="{w-40}" height="{h-40}" viewBox="115 85 210 300">'+doc(f,440,640).split('>',1)[1].rsplit('</svg>',1)[0]+'</svg>'
 if not new:s+=path(f'M{x+w-13} {y+h-22}l-12 8 9 6','none','#e5cba4',3)
 if garland:
  for i in range(23):
   u=i/22;xx=x+10+(w-20)*u;yy=y+22+115*math.sin(math.pi*u)
   s+=ell(xx,yy,9,9,'#faf3d9','#c5c4a7',1.5)
 return s

def wallclock(x,y,night=False):
 return ell(x,y,48,48,'#e6deca')+ell(x,y,39,39,'#f6efdb')+line(x,y,x-2,y-24,DARK,3)+line(x,y,x+25,y+6,DARK,3)+ell(x,y,3,3,DARK)
def shelf(x,y,w=330,old=True,new=False):
 s=rect(x-8,y-5,w+16,21,'#a3805b',5)+poly([(x+12,y+16),(x+58,y+16),(x+16,y+56)],'#b39a74')+poly([(x+w-12,y+16),(x+w-58,y+16),(x+w-16,y+56)],'#b39a74')
 if old:s+=cup(x+82,y-9,.72,crack=True)
 if new:s+=cup(x+215,y-9,.8,blue=True)
 return s

def basket(x,y,k=1):
 s=path('M-68-60Q0-112 68-60L51 5Q0 29-51 5Z','#b69b65')
 for xx in [-35,-15,10,32]:s+=line(xx,-55,xx*.8,4,'#8e805b',2)
 for xx,dy in [(-40,-99),(-10,-115),(27,-107),(48,-86)]:s+=path(f'M{xx} -53Q{xx-48} {dy-27} {xx-9} {dy}Q{xx+40} {dy-8} {xx} -53Z','#7d9361')
 return group(s,x,y,k)

def people(spec):
 s=''
 for j,a in enumerate(spec):
  n,x,y,k,po,em=a[:6];kw=a[6] if len(a)>6 else {}
  s+=ell(x,y-1,55*k,9*k,'#b0a187','none')
  f=actor(n,1+j*.3,x,ground=y,scale=k,poses=POSES[po],emotion=em,nod=kw.get('nod',0),view=kw.get('view','front'),ident=f'env{j}')
  if kw.get('blue'):f=f.replace('#657653','#355d88').replace('#eee2c7','#d9ae57')
  s+=f
 return f'<g stroke="{DARK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{s}</g>'

# Native stage builders return environment planes and optional foreground occlusion.
def kitchen(close=False):
 p=palette();bg=rect(0,0,1920,830,'#e7dfcb',0,'none')+floor(820,'#cec3a8')
 bg+=rect(0,660,1920,161,'#b8c7b7',0,'none')+line(0,660,1920,660,'#99ac9e',3)
 bg+=window(1370,225,335,330)+rect(110,205,310,200,'#b7c2a9',12)+line(265,210,265,400)
 for x in [243,283]:bg+=line(x,290,x,330,INK,5)
 bg+=rect(182,440,350,19,'#a48762',5)
 for j in range(3):bg+=rect(210+j*98,370,67,67,['#d1aa68','#bdc7ae','#acbba5'][j],10)+rect(215+j*98,363,57,12,'#8e846a',4)
 bg+=shelf(690,310,370,True,False)
 # Fridge scale and water filter are domestic, not restaurant equipment.
 bg+=rect(104,550,259,440,'#c0cbc1',18)+line(110,695,357,695)+line(322,724,322,820,INK,5)+line(322,595,322,655,INK,5)
 bg+=rect(1372,645,382,207,'#c4b79b',8)+rect(1354,625,418,27,'#8f9e91',7)
 bg+=rect(1395,647,165,150,'#cfbea0',8)+rect(1582,647,146,150,'#cfbea0',8)
 bg+=rect(1400,584,122,38,'#5f706b',6)+ell(1432,583,20,5,'#afb9a8')+ell(1490,583,20,5,'#afb9a8')+kettle(1458,580,.9)
 # Domestic sink, water filter and drying rack; keep face space uncluttered.
 bg+=rect(1015,645,325,207,'#c4b79b',8)+rect(996,625,359,27,'#8f9e91',7)
 bg+=ell(1177,635,105,20,'#b1bfb3')+ell(1177,633,79,12,'#879d96')
 bg+=path('M1200 621V567Q1200 529 1165 529Q1133 529 1133 560','none','#6f8179',9)+line(1212,597,1235,597,'#6f8179',7)
 bg+=rect(1009,665,145,149,'#cfbea0',7)+rect(1172,665,149,149,'#cfbea0',7)
 bg+=rect(601,461,137,152,'#c4d1c1',13)+rect(618,475,104,58,'#a0bcb2',8)+line(665,612,665,636,'#6b8177',7)+rect(644,603,44,12,'#7b9185',4)
 bg+=rect(1574,601,137,24,'#a9b8a8',5)
 for px in [1600,1635,1670]:bg+=ell(px,574,12,28,'#d0d8c7')
 bg+=line(1114,288,1274,288,'#9f9378',5)
 for px in [1135,1192,1250]:bg+=line(px,290,px,349,'#879b8e',5)+ell(px,362,11,18,'#b6c3b2')

 fg=''
 if close:
  # Insert stage keeps the same left-to-right shelf/window axis.
  fg+=rect(0,928,1920,152,'#b4a087',0,'none')+rect(0,915,1920,27,'#8f9c92',0)+cup(1178,916,2.15,crack=True)
  fg+=rect(1470,923,266,22,'#a8b9ac',5)+path('M1490 927L1502 1024H1670L1663 928Z','#d9d5bb')
 return {'background':bg,'midground':'','foreground':fg}

def house(night=False,storm=False):
 p=palette(night);bg=rect(0,0,1920,1080,p['sky'],0,'none')
 bg+=path('M0 440Q120 280 260 410Q430 265 590 385Q770 285 920 420V830H0Z',p['leaf'],'none')
 bg+=path('M1550 300Q1730 180 1920 330V820H1510Z',p['leaf'],'none')
 bg+=rect(0,800,1920,280,'#c6b18e' if not night else '#65746e',0,'none')
 # Same home footprint, gate and door across daylight/storm variants.
 bg+=rect(515,370,1225,461,p['wall'],4)+poly([(450,380),(650,190),(1700,190),(1835,380)],'#7e9290' if not night else '#526771')
 for x in range(660,1740,140):bg+=line(x,205,x+70,365,'#627b7d' if not night else '#425966',3)
 bg+=rect(474,369,1358,35,p['wood'],3)+rect(480,809,1340,40,'#b49f80',3)+rect(442,849,1411,29,'#bdab8b',3)
 bg+=door(1390,430,215,378,True,night)+window(835,445,254,238,night)
 bg+=rect(1180,397,23,430,p['wood'],3)+rect(541,397,23,430,p['wood'],3)+chair(1300,819,.63)
 bg+=plant(1775,865,.96,night)+plant(603,817,.66,night)+basket(920,887,.68)
 bg+=line(85,760,380,760,INK,5)+line(105,650,105,865,INK,9)+line(365,650,365,865,INK,9)
 for x in [125,171,219,267,315,349]:bg+=line(x,672,x,847,INK,5)
 bg+=line(108,673,365,673,INK,5)+line(115,843,365,843,INK,5)
 bg+=path('M185 1080Q260 951 454 881H1470Q1220 977 1210 1080Z','#d7c7a8' if not night else '#768383','none')
 bg+=ell(218,932,126,28,'#bec4ad' if not night else '#536d74','none')
 if storm:
  bg+=path('M0 168Q140 90 280 168Q410 81 570 156Q730 75 880 160Q1040 85 1200 150Q1380 83 1550 147Q1750 67 1920 140V0H0Z','#4e626b','none')
  # Static weather keys, not animated rain. Roof gutters and drips follow roof edge.
  for x in range(30,1920,105):bg+=line(x,80+(x%4)*75,x-28,155+(x%4)*75,'#8fa5a6',3)
  for x in [472,1830]:bg+=path(f'M{x} 405Q{x+8} 608 {x-15} 806','none','#9aafb0',5)
  bg+=ell(420,918,78,13,'none','#a5b9b2',3)+ell(1660,938,96,15,'none','#a5b9b2',3)
 return {'background':bg,'midground':'','foreground':''}

def veranda(dusk=False,wedding=False,post=False):
 p=palette(dusk);bg=rect(0,0,1920,1080,p['wall'],0,'none')+floor(835,p['floor'])
 # Veranda is the closer axis of the courtyard's door-right / window-left architecture.
 bg+=rect(0,0,1920,115,p['wood'],0,'none')+rect(80,115,33,740,p['wood'],5)+rect(1790,115,33,740,p['wood'],5)
 bg+=window(190,270,330,338,dusk,True)+door(1410,258,258,577,True,dusk)
 if post:
  # A readable village-kitchen glimpse occupies only the open half of the same doorway.
  inset=rect(1529,270,134,560,'#c3bd9e',0,'none')+rect(1530,673,134,157,'#a99979',4)+rect(1529,659,137,20,'#84988b',4)
  inset+=rect(1536,456,122,15,'#9f8660',3)+rect(1546,405,39,49,'#b8c4a8',7)+rect(1603,405,39,49,'#c5ad76',7)+kettle(1591,654,.6)
  bg+=inset
 bg+=photo(1060,207,170,218)+shelf(1025,500,263,True,post)
 bg+=chair(1225,970,.93)+stool(600,933,.85)+plant(1733,903,.88,dusk)
 bg+=rect(132,844,1650,20,'#a79780',4)
 if wedding:
  # A small domestic ceremony, not an invented ornate event hall.
  bg+=path('M125 157Q950 269 1797 157','none','#b4a16d',3)
  for i in range(25):
   x=150+i*67;y=157+98*math.sin(math.pi*i/24);bg+=ell(x,y,7,10,'#f4e8b9','#c2b98e',1)
  bg+=chair(782,966,.95)+chair(1110,966,.95)
 else:bg+=table(900,998,330,175)+cup(850,821,.85,blue=False)+kettle(970,820,.8)
 return {'background':bg,'midground':'','foreground':''}

def childhood():
 bg=rect(0,0,1920,1080,'#ded2b6',0,'none')+floor(825,'#c8ac83')
 bg+=window(160,230,300,350,False,True)+door(1415,235,250,590)
 bg+=rect(145,719,390,124,'#92856b',9)+rect(127,698,428,30,'#c3a77a',6)+line(190,745,490,745,'#b9a580',3)
 bg+=rect(1050,375,225,18,'#aa845d',4)
 for j in range(3):bg+=ell(1086+j*68,357,24,18,'#bac5b8')
 bg+=line(730,178,730,245,'#796d59',4)+ell(730,262,48,12,'#c4b170')
 bg+=stool(1140,982,.9)+basket(1750,920,.7)
 return {'background':bg,'midground':'','foreground':''}

def grocery(sold=False):
 bg=rect(0,0,1920,1080,'#d8dcc6',0,'none')+floor(882,'#bda684',False)
 bg+=rect(212,230,1370,650,'#baa381',4)+rect(324,340,1120,540,'#7d8270',3)
 bg+=poly([(165,335),(251,215),(1554,215),(1653,335)],'#6b8985')
 for x in range(190,1630,130):bg+=path(f'M{x} 332v20q58 30 116 0v-20Z','#71918a')
 bg+=rect(350,140,1050,99,'#e3d3aa',9)+label('আনোয়ার মুদি দোকান',875,207,46,center=True)
 for y in [456,603,745]:bg+=rect(376,y,1018,18,'#b79464',3)
 if not sold:
  for row,y in enumerate([449,596,738]):
   for j in range(8):
    x=406+j*124;col=['#c8b886','#c7b08a','#aabca1','#be8666'][j%4]
    bg+=rect(x,y-87,72,84,col,9)+rect(x+4,y-93,64,13,'#9a8b67',3)
    bg+=rect(x+10,y-58,52,25,'#e1d4b5',4,'none')
  for j in range(6):
   x=1210+j*35;bg+=rect(x,360,27,53,'#c4ab6f' if j%2 else '#c29c78',3)
 else:
  bg+=rect(389,611,160,122,'#bea37a',5)+line(470,615,470,729,'#9a805c',3)+rect(1148,654,191,79,'#b59a73',4)
  bg+=rect(323,331,1122,115,'#929382',3)
  for yy in range(345,445,20):bg+=line(328,yy,1441,yy,'#737c70',2)
 bg+=plant(1740,920,.9)
 fg=rect(314,801,1160,211,'#a9835b',7)+rect(290,775,1205,41,'#d1b58b',6)
 for x in [335,702,1082]:fg+=rect(x,834,338,131,'none',6,'#8b6d4e',3)
 if not sold:
  fg+=path('M480 767V670M430 680H530','none',INK,5)+ell(430,698,46,10,'#9baba2')+ell(530,698,46,10,'#9baba2')+rect(464,750,35,23,'#9baba2',5)
  fg+=poly([(1210,772),(1360,772),(1348,744),(1206,744)],'#d8c6a0')
 return {'background':bg,'midground':'','foreground':fg}

def gate():
 bg=house()['background']
 # Alternate gate-axis crop; rickshaw belongs to the farewell memory.
 fg='';s=''
 for xx in [-145,155]:s+=ell(xx,0,77,77,'#6a756c')+ell(xx,0,64,64,'#c6c0a2')
 for xx in [-145,155]:
  for a in range(0,360,45):s+=line(xx,0,xx+61*math.cos(math.radians(a)),61*math.sin(math.radians(a)),'#87958a',2)
 s+=line(-145,-2,155,-2,'#586b65',8)+poly([(-115,-10),(-100,-165),(104,-165),(142,-10)],'#9d7052')
 s+=rect(-93,-189,192,39,'#b28a59',12)+path('M-126-190Q-130-415 50-420Q191-402 184-206Z','#536f6a')
 s+=path('M-110-198Q-112-386 42-396Q163-384 165-208','none','#c1ad7b',7)+line(151,-15,300,-143,'#536f6a',9)+line(300,-143,342,-118,'#536f6a',9)
 fg+=group(s,1440,992,.85)
 return {'background':bg,'midground':'','foreground':fg}

def hospital():
 bg=rect(0,0,1920,1080,'#d5ded6',0,'none')+floor(824,'#c6cec3')
 bg+=poly([(1310,135),(1820,330),(1820,824),(1310,1030)],'#b7c5bc')+poly([(1310,135),(1920,270),(1920,0),(0,0),(0,135)],'#eef0df','none')
 bg+=rect(0,605,1310,220,'#a8beb2',0,'none')+line(0,605,1310,605,'#849f96',4)
 bg+=rect(750,230,270,593,'#a1b8ae',7)+rect(781,267,209,155,'#c3d5c8',7)+rect(773,438,223,40,'#d3dbc9',4)+label('চিকিৎসা কক্ষ',884,468,23,center=True)
 bg+=window(110,230,331,296)+rect(1090,282,158,229,'#b4a178',7)+rect(1103,295,132,204,'#e7e2ca',3)
 for j in range(4):bg+=line(1122,331+j*42,1212,331+j*42,'#a6af9e',3)
 bg+=rect(460,80,530,39,'#f5f0d9',9)+line(1307,136,1307,1030,'#a1b4a7',4)
 for xx,y,w,h in [(1390,345,115,390),(1600,401,90,327)]:bg+=rect(xx,y,w,h,'#7c9a91',5)+rect(xx+12,y+20,w-24,95,'#b5c9bb',4)
 bg+=line(1430,790,1830,778,'#8baba0',6)
 # Waiting bench remains to one side, so standing scale-reference cast does not pretend to sit.
 bg+=rect(115,702,485,91,'#92a89a',7)+rect(95,797,525,25,'#9fb1a0',6)+line(130,821,130,920,INK,10)+line(584,821,584,920,INK,10)
 bg+=rect(1670,819,78,127,'#90a89b',12)+rect(1657,803,103,25,'#a7baab',7)
 return {'background':bg,'midground':'','foreground':''}

def living(night=False):
 p=palette(night);bg=rect(0,0,1920,1080,p['wall'],0,'none')+floor(825,p['floor'])
 bg+=window(180,205,340,382,night,True)+door(1480,240,240,585,True,night)+wallclock(1210,208)
 bg+=rect(602,290,270,190,'#ad8c62',7)+rect(618,306,238,158,'#c2ccb4',3)
 bg+=path('M625 442Q706 370 784 429Q820 380 850 395V457H625Z','#a2b499','none')
 bg+=rect(115,701,488,126,'#98a68a',27)+rect(103,762,512,118,'#87977e',18)
 for x in [129,367]:bg+=rect(x,732,223,99,'#a4af94',16)
 bg+=rect(85,759,49,136,'#798e76',15)+rect(585,759,49,136,'#798e76',15)+line(129,896,129,923,INK,10)+line(585,896,585,923,INK,10)
 bg+=plant(1771,901,.95,night)+rect(1360,710,82,147,'#b6946c',7)+line(1380,849,1380,888,INK,7)+line(1422,849,1422,888,INK,7)
 bg+=line(1402,706,1402,600,INK,5)+path('M1343 608L1366 548H1438L1460 608Z','#d4bc7b')
 bg+=rect(680,822,103,99,'#b19a64',16)+path('M700 823V805Q728 774 762 805V823','none',INK,7)
 # Low coffee table is deliberately outside the character blocking lane.
 bg+=table(349,1052,480,118)+cup(259,932,.7,blue=False)+rect(380,918,105,17,'#9aa78e',3)
 return {'background':bg,'midground':'','foreground':''}

def dhaka():
 bg=rect(0,0,1920,1080,'#d1d9cd',0,'none')+floor(825,'#bebda7')
 bg+=window(1110,180,385,330)+rect(141,240,264,595,'none',6,'#6e847a',7)
 for y in [363,540,720]:bg+=rect(135,y,277,17,'#8b9c89',4)
 for j in range(5):bg+=rect(160+j*37,274,26,84,['#9aa887','#b7a275','#8caa9f'][j%3],3)
 bg+=rect(175,431,170,101,'#b2a079',5)+line(242,432,242,527,'#968466',3)+rect(171,597,160,112,'#8c9e90',9)
 bg+=rect(1242,725,490,99,'#9baf9c',12)+rect(1225,701,522,35,'#c0cbb2',7)+rect(1274,646,161,53,'#e6dfc4',14)
 bg+=line(1257,824,1257,916,INK,9)+line(1707,824,1707,916,INK,9)
 bg+=rect(523,628,475,31,'#b3986c',6)+line(550,660,550,908,INK,10)+line(973,660,973,908,INK,10)
 bg+=rect(669,505,192,117,'#697e74',8)+rect(681,517,167,92,'#bfd0bd',4)+poly([(659,622),(870,622),(891,636),(641,636)],'#879b8a')
 bg+=rect(895,578,49,46,'#9e8560',6)
 for xx in [904,918,929]:bg+=line(xx,578,xx+3,543,'#7c8b76',4)
 bg+=rect(1770,476,17,277,'#8b9b86',4)+path('M1779 515Q1710 502 1710 565L1717 686H1833L1840 565Q1840 502 1779 515Z','#9f9477')
 return {'background':bg,'midground':'','foreground':''}

def bedroom():
 bg=rect(0,0,1920,1080,'#77868a',0,'none')+floor(830,'#777a73')+window(165,225,355,343,True,True)
 bg+=rect(1250,490,440,271,'#8f8974',13)+rect(1210,706,526,126,'#a5aa91',9)+rect(1228,669,490,67,'#c1bda1',13)+rect(1270,618,180,61,'#cec5a7',18)
 bg+=path('M1450 674Q1580 648 1717 683V780H1440Z','#8d9b8a')+line(1240,831,1240,946,INK,10)+line(1700,831,1700,946,INK,10)
 bg+=line(1220,90,1220,610,'#b3baa4',3)+line(1730,90,1730,650,'#b3baa4',3)+path('M1215 115Q1480 222 1740 115V287Q1470 340 1215 287Z','#acb3a2')
 bg+=rect(680,573,235,213,'#8e826d',7)+rect(668,558,260,22,'#a59375',5)+rect(704,603,187,135,'none',4)+ell(793,668,8,6,'#c0b18b')
 bg+=line(800,551,800,503,INK,4)+ell(800,482,33,45,'#d6c188')+rect(766,522,68,18,'#b29c6a',5)+ell(800,473,9,18,'#eee0a1','none')
 bg+=rect(1035,200,150,167,'#a7997c',6)+rect(1049,213,122,138,'#c9c5ab',3)+label('আল্লাহ',1110,285,28,center=True)
 bg+=stool(634,978,.9)
 return {'background':bg,'midground':'','foreground':''}

def lane():
 bg=rect(0,0,1920,1080,'#dce4d3',0,'none')+path('M0 390Q170 270 370 404Q610 235 828 386Q1270 215 1510 383Q1750 250 1920 359V820H0Z','#a3b495','none')
 bg+=poly([(0,388),(615,492),(615,842),(0,843)],'#c4b798')+poly([(1920,379),(1410,495),(1410,842),(1920,843)],'#d0c3a3')
 bg+=poly([(0,360),(626,470),(656,502),(0,405)],'#8d9b85')+poly([(1920,350),(1394,473),(1370,506),(1920,403)],'#98a58c')
 bg+=path('M614 842H1410L1900 1080H10Z','#cbb692','none')
 bg+=line(258,630,258,900,INK,8)+line(402,651,402,906,INK,8)+line(258,646,402,676,INK,7)
 for x in [282,318,354,386]:bg+=line(x,655+(x-258)*.2,x,884,INK,4)
 bg+=poly([(1565,556),(1730,521),(1730,840),(1565,840)],'#8fa08c')
 bg+=path('M470 426Q1130 242 1600 400','none','#6e7b6c',3)+plant(1650,929,1.2)+plant(136,911,.8)
 bg+=path('M624 871Q778 865 881 896Q725 916 585 898Z','#b7c4ad','none')
 return {'background':bg,'midground':'','foreground':''}

def sewing():
 bg=rect(0,0,1920,1080,'#dadbc5',0,'none')+floor(825,'#c4b99d')+window(158,230,324,338,False,True)+door(1480,245,240,580)
 bg+=rect(655,260,260,19,'#ab8964',5)
 for j in range(5):bg+=rect(680+j*42,202,29,55,['#c7ae77','#b6c3a6','#bd8669'][j%3],4)
 bg+=rect(112,733,395,142,'#a58b66',8)+rect(99,713,424,28,'#bba174',5)+line(263,744,263,875,INK,3)
 bg+=table(1182,970,540,270,'#ab8c65')
 # Manual machine: dark arm, wheel, needle, bed and treadle are separate readable shapes.
 bg+=rect(1005,665,345,28,'#3f514b',7)+path('M1040 659V577Q1040 544 1081 544H1222Q1263 544 1263 584V659H1219V606H1100V659Z','#40534c')
 bg+=ell(1274,580,47,47,'#52685c')+ell(1274,580,31,31,'#b8bca0')+ell(1274,580,11,11,'#647b69')
 bg+=line(1062,611,1062,666,'#d5ceb4',4)+rect(1048,662,42,6,'#bec4ae',2)+rect(1195,523,18,23,'#a68d63',3)
 bg+=path('M1047 683Q1022 739 1065 797L1165 786L1160 690Z','#c3a580')
 bg+=poly([(1085,851),(1262,851),(1288,911),(1061,911)],'#5b6c5b')+line(1125,838,1125,910,INK,4)+line(1200,838,1200,910,INK,4)
 bg+=stool(1370,1000,.82)+plant(1800,927,.7)
 return {'background':bg,'midground':'','foreground':''}

def photo_room(state='before'):
 final=state=='final';ann=state=='anniversary';night=False
 bg=rect(0,0,1920,1080,'#e2d7bf' if not final else '#ddd0b6',0,'none')+floor(825,'#c9b393')
 bg+=window(160,222,335,340,False,True)+door(1550,255,235,570)
 bg+=photo(1185,213,206,265,final,ann)+shelf(1118,561,355,True,state not in ('before','final'))
 bg+=rect(1110,752,369,80,'#ad9570',6)+rect(1090,733,409,22,'#bda47a',5)+line(1141,833,1141,916,INK,9)+line(1445,833,1445,916,INK,9)
 bg+=plant(1758,927,.87)+chair(966,971,.93)+stool(560,969,.95)
 if ann:bg+=rect(1135,709,130,23,'#d0bf91',5)+ell(1338,715,50,15,'#d5c49a')
 if final:bg+=table(1370,1054,346,135)+cup(1290,916,.85,blue=True)+kettle(1442,917,.75)
 return {'background':bg,'midground':'','foreground':''}

def market():
 bg=rect(0,0,1920,1080,'#dce1cd',0,'none')+rect(0,780,1920,300,'#c6b18b',0,'none')
 bg+=path('M0 415Q170 260 330 390Q590 230 800 380Q1100 230 1350 385Q1660 230 1920 360V825H0Z','#acba9a','none')
 # Shop orientation lock: stationery left, frame shop right, lane opens in the middle.
 bg+=rect(0,290,650,520,'#ccb995',3)+rect(80,450,455,348,'#829781',3)+rect(40,337,535,75,'#e2d1a6',6)+label('করিম স্টেশনারি',304,388,35,center=True)
 bg+=poly([(0,435),(650,435),(700,515),(0,515)],'#9aa880')
 for j in range(8):bg+=path(f'M{j*84} 512v18q38 25 78 0v-18Z','#b9b78b')
 for j in range(7):bg+=rect(105+j*52,544,35,114,['#bca269','#9bbaa2','#c29274'][j%3],4)
 bg+=rect(88,689,472,109,'#b49a72',6)+rect(1362,290,558,520,'#c5b28f',3)+rect(1428,441,410,356,'#898e76',3)
 bg+=rect(1398,336,471,75,'#dfcaa0',6)+label('ছবি বাঁধাই',1635,388,38,center=True)+poly([(1335,435),(1920,435),(1920,514),(1297,514)],'#aa9371')
 for j in range(3):bg+=rect(1458+j*117,477,90,127,'#c4a372',4)+rect(1470+j*117,489,66,103,'#b1bda1',3)
 bg+=poly([(651,811),(1363,811),(1780,1080),(110,1080)],'#d5c29e','none')
 bg+=line(560,160,560,311,'#718170',7)+line(1450,145,1450,311,'#718170',7)+path('M0 176Q980 302 1920 158','none','#7d8977',3)
 bg+=basket(160,935,1.05)+basket(380,950,.85)+plant(1798,929,.85)
 bg+=ell(1280,982,117,16,'#b2bdab','none')
 return {'background':bg,'midground':'','foreground':''}

def frameshop():
 bg=rect(0,0,1920,1080,'#d7d0b3',0,'none')+floor(828,'#c2ab86')+door(1530,250,240,578)
 bg+=rect(105,130,1240,83,'#e4d1a4',7)+label('ছবি বাঁধাই ও ফ্রেম',725,187,42,center=True)
 for j,(x,y,w,h) in enumerate([(132,285,167,238),(363,291,222,176),(662,282,175,231),(922,294,229,172)]):
  bg+=rect(x,y,w,h,['#a78359','#b59b68','#8e8264'][j%3],6)+rect(x+13,y+13,w-26,h-26,'#d6dac0',3)
 bg+=rect(150,583,1125,28,'#a58c67',4)
 for j in range(5):bg+=line(182+j*48,577,182+j*48,520,['#a7855e','#b59c68'][j%2],12)
 bg+=rect(144,753,415,135,'#b19c73',7)+rect(131,727,442,31,'#d0b78b',7)
 bg+=photo(250,546,125,166,True)
 bg+=plant(1820,950,.8)
 return {'background':bg,'midground':'','foreground':''}

def mitu_photo_corner():
 layers=living(False)
 landscape=rect(602,290,270,190,'#ad8c62',7)+rect(618,306,238,158,'#c2ccb4',3)+path('M625 442Q706 370 784 429Q820 380 850 395V457H625Z','#a2b499','none')
 layers['background']=layers['background'].replace(landscape,photo(653,241,181,233,True))
 return layers

def mitu_sleeping_area():
 p=palette(True)
 bg=rect(0,0,1920,1080,'#7e8c8b',0,'none')+floor(832,'#7b7e74')+window(170,215,324,349,True,True)
 bg+=door(680,246,218,586,True,True)+rect(1630,494,149,303,'#9b9175',13)
 bg+=rect(1075,742,705,105,'#b1ad94',12)+rect(1084,699,683,58,'#d0c8aa',15)+rect(1582,675,160,54,'#ddd3b5',17)
 bg+=line(1105,848,1105,947,INK,11)+line(1745,848,1745,947,INK,11)
 bg+=rect(1000,698,57,130,'#968c71',6)+line(1028,691,1028,623,INK,5)+path('M975 632L996 576H1061L1080 632Z','#cbb578')
 sleeper=actor('piu',1,220,ground=474.5,scale=1,poses=POSES['rest'],emotion='neutral',isblink=True,ident='sleep')
 fixed=f'<g id="sleeping-piu-fixture" stroke="{DARK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" transform="translate(1810 555) rotate(90) scale(.8)">{sleeper}</g>'
 # Blanket covers body only; the child's face stays clear on the pillow.
 blanket=path('M1100 704Q1310 672 1575 713V812H1092Z','#99a88e')+path('M1110 721Q1330 691 1572 731','none','#c2c5a6',4)
 bg+=blanket
 return {'background':bg,'midground':'','foreground':'','fixed-character-fixture':fixed+blanket}

# Character placements are scale/style fixtures, not locked shot blocking or final acting.
SCENES=[
 dict(id='E01',family='kitchen',title='মিতুর রান্নাঘর · দিনের master',en='Mitu kitchen / daylight',build=lambda:kitchen(),cast=[('mitu',860,983,1.04,'rest','worried')],shots=['S01','S03','S04','S06','S08'],note='Window right; memory cup shelf centre-left. Clear standing lane between fridge and counter.'),
 dict(id='E02',family='kitchen',title='রান্নাঘর · কাপ ও কাউন্টার insert stage',en='Kitchen / cup insert axis',build=lambda:kitchen(True),cast=[('mitu',810,983,1.04,'heart','sad')],shots=['S02'],note='Same room axis. Enlarged cracked cup is in the near foreground, not a second cup on the shelf.'),
 dict(id='E03',family='homestead',title='আমেনার বাড়ি · উঠান ও প্রবেশপথ',en='Amena homestead / courtyard day',build=lambda:house(),cast=[('amena',1105,971,.91,'rest','smile'),('mitu',689,1007,1.02,'rest','neutral')],shots=['S19','S20','S24','S25','S33','S51','S56','S66','S75'],note='Persistent geography: gate left, veranda centre, door right, roof/gutters fixed in storm variant.'),
 dict(id='E04',family='veranda',title='বারান্দা · চা ও কথোপকথন',en='Veranda / daytime conversation',build=lambda:veranda(),cast=[('mitu',620,976,1.02,'rest','worried'),('amena',1390,977,1.02,'rest','sad')],shots=['S05','S07','S26','S27','S28','S29','S30','S31','S32','S39','S40','S41','S42'],note='Closer courtyard axis: window left, doorway right. The spare chair remains a real physical object.'),
 dict(id='E05',family='childhood-room',title='শৈশবের ঘর · আব্বা ও দুই ভাইবোন',en='Childhood room / family memory',build=childhood,cast=[('mitu_child',740,985,1.02,'rest','smile'),('rakib_child',1035,985,1.02,'cross','annoyed'),('anwar',1360,985,1.02,'open','affection')],shots=['S11','S12'],note='Warm flat memory palette, not a glow/filter. Same family-home door/window design language.'),
 dict(id='E06',family='grocery',title='আনোয়ারের ছোট মুদি দোকান',en='Anwar grocery / stocked shop',build=lambda:grocery(),cast=[('anwar',910,951,1.15,'rest','smile')],shots=['S09','S10'],note='Jars, biscuit stock, hanging sachets, scale and ledger. Counter intentionally masks lower body.'),
 dict(id='E07',family='grocery',title='একই মুদি দোকান · বিক্রির পর',en='Same grocery / closure variant',build=lambda:grocery(True),cast=[('rakib',1604,987,.98,'rest','sad')],shots=['S18'],note='Exact same façade and shelf coordinates; depleted stock and lowered shutter, no redesign.'),
 dict(id='E08',family='gate',title='বাড়ির গেট · বিদায়ের রিকশা',en='Home gate / farewell staging',build=gate,cast=[('anwar',1060,1001,1.04,'heart','affection'),('mitu',735,1010,1.04,'rest','sad')],shots=['S13','S14'],note='Environment/scale review only. Mitu retains baseline outfit here; period bridal costume is not designed or approved.'),
 dict(id='E09',family='hospital',title='জেলা হাসপাতালের অপেক্ষার বারান্দা',en='Hospital / waiting corridor',build=hospital,cast=[('mitu',725,988,1.03,'rest','sad'),('amena',1045,988,1.03,'apology','held_tears')],shots=['S15','S16','S17'],note='Quiet waiting bench, muted cool walls and real corridor depth. No body, blood or graphic medical imagery.'),
 dict(id='E10',family='living',title='মিতুর বসার ঘর · দিনের আলো',en='Mitu living room / day',build=lambda:living(),cast=[('mitu',875,987,1.04,'rest','thinking'),('piu',1195,987,1.04,'open','curious')],shots=['S38','S52','S53','S54','S55'],note='Window left, practical lamp right, child bag and low table; faces remain against quiet wall.'),
 dict(id='E11',family='living',title='একই বসার ঘর · রাতের আলাপ',en='Same living room / night',build=lambda:living(True),cast=[('mitu',875,987,1.04,'cross','worried'),('mahbub',1188,987,1.04,'open','neutral')],shots=['S34','S35','S47'],note='Furniture and architecture unchanged. Flat night palette; characters retain reference colours for this fit review.'),
 dict(id='E12',family='dhaka-room',title='রাকিবের ঢাকার ছোট ঘর ও কাজের কোণ',en='Rakib Dhaka / rented work corner',build=dhaka,cast=[('rakib',1084,989,1.04,'rest','guilty')],shots=['S36','S37','S49'],note='Compact rack, desk, work bag and bed. No generic skyline or invented city montage.'),
 dict(id='E13',family='homestead',title='একই বাড়ি · ঝড়বৃষ্টির রাত',en='Same homestead / storm night',build=lambda:house(True,True),cast=[('amena',1272,820,.61,'rest','neutral')],shots=['S21'],note='Roof, door, windows, gate and veranda match E03 exactly. Weather marks are static review keys, not animation.'),
 dict(id='E14',family='veranda',title='আমেনার বারান্দা · অন্ধকারে বৃষ্টি শোনা',en='Same veranda / power-cut rain night',build=lambda:veranda(dusk=True),cast=[('amena',1335,989,1.03,'rest','sad')],shots=['S22'],note='Same veranda as E04, before the new blue cup appears. This is the sheltered rain-listening axis, not a new bedroom.'),
 dict(id='E15',family='village-lane',title='শিউলির সঙ্গে দেখা · বাড়িফেরা গলি',en='Village lane / Mitu meets Shiuli',build=lane,cast=[('mitu',818,986,1.04,'rest','touched'),('shiuli',1147,986,1.04,'heart','held_tears')],shots=['S43','S45','S46'],note='Gate/wall rhythm supports a two-shot and hand-contact close-up later. No new anonymous foreground cast.'),
 dict(id='E16',family='sewing-room',title='শিউলির মায়ের সেলাই-মেশিনের কোণ',en='Shiuli family room / sewing machine',build=sewing,cast=[('shiuli',721,987,1.05,'heart','sad')],shots=['S44'],note='Dark manual machine, hand wheel, treadle and draped cloth. Machine stays here; not replaced by décor.'),
 dict(id='E17',family='veranda',title='ছোট ঘরোয়া বিয়ে · বারান্দার variant',en='Veranda / modest wedding setup',build=lambda:veranda(wedding=True),cast=[('amena',783,986,1.04,'rest','sad',{'blue':True}),('karim',1120,986,1.04,'rest','neutral')],shots=['S50'],note='Same veranda; restrained flower string only. Blue sari is the established palette variant, not a new costume.'),
 dict(id='E18',family='living',title='মিতুর নিজের ঘর · আব্বার আলাদা ছবি',en='Mitu living room / her own family photograph',build=mitu_photo_corner,cast=[('mitu',1040,985,1.04,'rest','sad')],shots=['S48'],note="Same Mitu living-room geometry as E10. A separate smaller family photograph stays here; Amena's wall photo and cup shelf are not relocated."),
 dict(id='E19',family='photo-room',title='ফিরে আসা · পুরোনো কাপের পাশে নীল কাপ',en='Same photo room / return after wedding',build=lambda:photo_room('return'),cast=[('amena',702,986,1.04,'open','smile'),('mitu',1007,986,1.04,'rest','touched'),('piu',1570,986,1.04,'rest','curious')],shots=['S57'],note='The new blue cup appears only now. Photo and old cup retain the exact E18 coordinates.'),
 dict(id='E20',family='photo-room',title='মৃত্যুবার্ষিকী · ছবির সামনে গন্ধরাজ',en='Same photo room / remembrance morning',build=lambda:photo_room('anniversary'),cast=[('amena',708,988,1.04,'heart','held_tears'),('mitu',1000,988,1.04,'rest','touched')],shots=['S65','S67','S68','S69','S70','S71'],note='Same photo/shelf; white garland is an additive state. New blue cup retained; memory object never used for drinking.'),
 dict(id='E21',family='bazaar',title='স্থানীয় বাজার · দুই দোকানের geography',en='Local bazaar / stationery and frame shop',build=market,cast=[('mitu',880,992,1.02,'rest','smile'),('amena',1180,992,1.02,'rest','smile')],shots=['S72'],note='Karim stationery on left, framing shop on right. Kept as a consistent lane map, not interchangeable shop fronts.'),
 dict(id='E22',family='frame-shop',title='ছবি বাঁধাইয়ের দোকান',en='Frame shop / new-frame counter',build=frameshop,cast=[('mitu',870,985,1.04,'rest','smile'),('amena',1195,985,1.04,'heart','touched')],shots=['S73','S74'],note='New frame appears after purchase. Shop interior matches the right-hand framing shop in E21.'),
 dict(id='E23',family='veranda',title='বারান্দা · সন্ধ্যার সংসার ও বাড়তি চেয়ার',en='Same veranda / dusk and spare chair',build=lambda:veranda(dusk=True,post=True),cast=[('amena',704,983,1.02,'rest','smile'),('karim',1000,983,1.02,'open','awkward'),('piu',1575,983,1.02,'rest','joy')],shots=['S62','S63','S64','S81','S84'],note='Same door/window/photo/shelf and chair locations as E04. E84 uses a reframing of the spare chair, not a second house.'),
 dict(id='E24',family='photo-room',title='শেষ দৃশ্য · নতুন ফ্রেম ও নীল শাড়ি',en='Same photo room / final frame and sari',build=lambda:photo_room('final'),cast=[('mitu',714,987,1.04,'rest','touched'),('amena',1010,987,1.04,'rest','smile',{'blue':True})],shots=['S76','S77','S78','S79','S80','S83'],note='Only frame state changes; photograph and shelf anchors are unchanged. Old cup remains on shelf, new cup is for serving.'),
 dict(id='E25',family='homestead',title='একই বাড়ি · শান্ত সন্ধ্যার exterior',en='Same homestead / calm evening exterior',build=lambda:house(True,False),cast=[('amena',1272,820,.61,'rest','smile'),('karim',1120,820,.61,'rest','smile')],shots=['S82'],note='Same E03/E13 house with no storm or rain marks. Evening settles calmly; veranda scale references stay under the roof.'),
 dict(id='E26',family='mitu-sleeping-area',title='মিতুর ঘর · ঘুমন্ত পিউ ও কাঁথা',en='Mitu home / Piu sleeping area at night',build=mitu_sleeping_area,cast=[('mitu',730,989,1.03,'rest','worried')],shots=['S23'],note='Separate domestic sleeping-area axis for the quilt phone call. Piu is a static closed-eye fit drawing with face uncovered, not a sleeping animation.'),
 dict(id='E27',family='veranda',title='ফিরে আসার বারান্দা · চা ও রান্নাঘরের দরজা',en='Same veranda / post-wedding tea and kitchen threshold',build=lambda:veranda(post=True),cast=[('mitu',620,980,1.02,'rest','smile'),('amena',1380,980,1.02,'rest','smile'),('piu',1640,980,1.02,'rest','curious')],shots=['S58','S59','S60','S61'],note='Same E04 structural anchors. Post-wedding blue cup is added to the shelf; practical kitchen appears through the same right-hand doorway. Active service cup is ivory, not a duplicate P05.'),
]

def remove_duplicate_insert_cup(layers):
 # E02 is a hero insert angle: hide the distant shelf cup rather than implying two P01s.
 layers['background']=layers['background'].replace(shelf(690,310,370,True,False),shelf(690,310,370,False,False))
 return layers

def main():
 for folder,pattern in [('svg','*.svg'),('backgrounds','*.svg'),('previews','*.jpg')]:
  for stale in (O/folder).glob(pattern):stale.unlink()
 records=[];pages=[]
 for i,a in enumerate(SCENES):
  layers=a['build']()
  if a['id']=='E02':layers=remove_duplicate_insert_cup(layers)
  bgsvg=svg({k:v for k,v in layers.items() if k!='fixed-character-fixture'})
  full=svg({'background':layers['background'],'midground':layers['midground'],'fixed-character-fixture':layers.get('fixed-character-fixture',''),'character-fit-fixtures':people(a['cast']),'foreground':layers['foreground']})
  stem=a['id']+'-'+a['family'];(O/'backgrounds'/f'{stem}.svg').write_text(bgsvg);(O/'svg'/f'{stem}.svg').write_text(full)
  png=cairosvg.svg2png(bytestring=full.encode());im=Image.open(BytesIO(png)).convert('RGB');im.save(O/'previews'/f'{stem}.jpg',quality=94)
  # Approval pages reserve all labels outside the actual film stage.
  page=Image.new('RGB',(1920,1280),'#f4efe6');d=ImageDraw.Draw(page);d.rectangle((0,0,1920,108),fill='#2b1f22')
  d.text((35,18),a['id']+'  '+a['title'],font=B.B(33,True),fill=B.CREAM);d.text((36,65),a['en']+'  /  DESIGN REVIEW — NOT APPROVED',font=B.L(20),fill='#d5c8b1')
  page.paste(im,(0,110));d=ImageDraw.Draw(page)
  d.text((35,1202),'Panels: '+', '.join(a['shots']),font=B.L(18),fill=DARK)
  for j,l in enumerate(B.wrap(d,a['note'],B.L(19),1840)):d.text((35,1232+j*23),l,font=B.L(19),fill='#6f6759')
  pp=O/'previews'/f'{stem}-review.jpg';page.save(pp,quality=94);pages.append(pp)
  record={k:a[k] for k in ['id','family','title','en','shots','note']};record.update({'characters':[x[0] for x in a['cast']],'svg':f'svg/{stem}.svg','background_svg':f'backgrounds/{stem}.svg','preview':f'previews/{stem}.jpg','status':'pending-user-approval'})
  if a['id']=='E26':record['characters'].append('piu')
  records.append(record);print(a['id'],a['en'],flush=True)
 (O/'environment_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
 # A source-based shot coverage map, not a narration timing map.
 coverage={s:a['id'] for a in SCENES for s in a['shots']};expected={f'S{i:02}' for i in range(1,85)}
 assert set(coverage)==expected,sorted(expected-set(coverage))
 (O/'shot_environment_map.json').write_text(json.dumps(coverage,indent=2))
 contact=Image.new('RGB',(1920,math.ceil(len(SCENES)/3)*405),B.CREAM);d=ImageDraw.Draw(contact)
 for i,a in enumerate(records):
  im=Image.open(O/a['preview']);im.thumbnail((624,351));x=8+(i%3)*640;y=(i//3)*405;contact.paste(im,(x,y));d.text((x+4,y+357),a['id']+' · '+a['en'],font=B.L(17),fill=DARK)
 contact.save(O/'Environment_Contact_Sheet.jpg',quality=94)
 pdf=canvas.Canvas(str(O/'Environment_Design_Review_V1.pdf'),pagesize=(960,640));pdf.setTitle('Environment Design Review V1 — Character Fit Approval')
 for f in pages:pdf.drawImage(str(f),0,0,960,640);pdf.showPage()
 pdf.save()
 # Portable gallery includes both with-character and empty-set views as data URIs.
 payload=[]
 for a in records:
  withchars=base64.b64encode((O/a['svg']).read_bytes()).decode();bg=base64.b64encode((O/a['background_svg']).read_bytes()).decode()
  payload.append(dict(a,withchars='data:image/svg+xml;base64,'+withchars,bg='data:image/svg+xml;base64,'+bg,thumb='data:image/jpeg;base64,'+base64.b64encode((O/a['preview']).read_bytes()).decode()))
 build_gallery(payload)
 qa={'stage_count':len(records),'master_families':len({a['family'] for a in records}),'all_84_panels_mapped':True,'model_reference_commit':'55c97f82fd83e3b0c06d363da41139a610aa74c9','video_rendered':False,'user_approval':'pending','svg_files':54,'artwork':'code-authored flat vector','limitations':['Character placements are scale/style fixtures, not final shot blocking or approved acting.','Mitu bridal costume not designed; E08 uses baseline outfit for environment review.','Old cup location inconsistency between opening kitchen and later village shelf remains a source-script issue; no transfer invented.','No seated/contact/cloth animation certified.','Reverse/OTS/detail camera plates will be derived only after stage approval.']}
 (O/'review_scope.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
 print('DONE',qa,flush=True)

def build_gallery(data):
 html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Environment approval · 27 stages</title><style>
*{box-sizing:border-box}body{margin:0;background:#eee8da;color:#332f30;font:15px system-ui}header{background:#2b1f22;color:#f5ecdb;padding:26px 4vw}header small{color:#c7b99b;text-transform:uppercase;letter-spacing:2px}h1{font-size:28px;margin:8px 0}header p{margin:8px 0 0;color:#d6c9b3;line-height:1.55}.layout{display:grid;grid-template-columns:265px 1fr;min-height:80vh}aside{background:#e2d9c7;padding:15px;max-height:100vh;overflow:auto;position:sticky;top:0}aside button{display:block;text-align:left;background:transparent;border:0;border-radius:8px;width:100%;padding:10px;color:#655b4c;cursor:pointer;margin:3px 0}aside button.active{background:#2e6f5e;color:#fff7e8}main{padding:24px 3vw}.toolbar{display:flex;gap:9px;align-items:center;flex-wrap:wrap;margin-bottom:15px}button{font:inherit}.toolbar button,.download{background:#fff9ed;border:1px solid #baa98c;border-radius:8px;padding:10px 16px;cursor:pointer;color:#3a4438}.toolbar button.on{background:#2e6f5e;color:#fff6e5}#art{width:100%;display:block;border-radius:10px;background:#d4c6a9;box-shadow:0 6px 20px #493c2820}h2{margin:22px 0 6px;font-size:24px}.chip{display:inline-block;background:#ded3ba;border-radius:20px;padding:5px 11px;margin:6px 5px 6px 0;font-size:12px}.note{line-height:1.65;color:#6b6151;max-width:1000px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:28px}.card{border:1px solid #c7b99e;border-radius:10px;overflow:hidden;cursor:pointer;background:#faf4e6;text-align:left;padding:0}.card img{width:100%;display:block}.card span{display:block;padding:10px;font-size:13px}.status{font-size:12px;color:#aa723b;font-weight:700;letter-spacing:1px}footer{padding:24px 4vw;color:#6f6656;border-top:1px solid #cabda5}@media(max-width:900px){.layout{grid-template-columns:1fr}aside{position:static;max-height:200px;display:flex;overflow:auto}aside button{min-width:200px}.grid{grid-template-columns:repeat(2,1fr)}header h1{font-size:24px}}
</style><header><small>MAA-ER PASHE AREKTA CHAIR / ENVIRONMENT DESIGN REVIEW 01</small><h1>27 stages · locked character style · your approval first</h1><p>Flat SVG environments with V4 character scale references. Toggle characters off to inspect the empty set.<br>No new film animation is being produced from these unapproved stages. Every stage is pending your review.</p></header><div class="layout"><aside id="nav"></aside><main><div class="toolbar"><button onclick="go(current-1)">← Previous</button><button onclick="go(current+1)">Next →</button><button id="toggle" class="on" onclick="toggleCast()">Characters ON</button><a id="download" class="download" download="environment.svg">Download this SVG</a><span id="count"></span></div><img id="art" alt="Environment with locked character fixtures"><h2 id="title"></h2><div id="chips"></div><p class="note" id="note"></p><div class="status">PENDING USER APPROVAL · NOT FINAL SHOT BLOCKING</div><div id="grid" class="grid"></div></main></div><footer>Same-house variants retain structural anchors. Static design review only; no motion, seated-contact or cloth approval is claimed. All artwork is original code-authored SVG. Character baseline: v1.0.0-baseline.</footer><script>const DATA=__DATA__;let current=0,showCast=true;const el=x=>document.getElementById(x);function go(i){current=(i+DATA.length)%DATA.length;const a=DATA[current];el('art').src=showCast?a.withchars:a.bg;el('download').href=el('art').src;el('download').download=a.id+(showCast?'-with-characters':'-background')+'.svg';el('title').textContent=a.id+' · '+a.en;el('note').textContent=a.note;el('count').textContent=(current+1)+' / '+DATA.length;el('chips').innerHTML='';for(const text of ['Panels: '+a.shots.join(', '),'Cast: '+a.characters.join(', '),'Set family: '+a.family]){const c=document.createElement('span');c.className='chip';c.textContent=text;el('chips').append(c)}document.querySelectorAll('aside button').forEach((b,k)=>b.classList.toggle('active',k===current));}function toggleCast(){showCast=!showCast;el('toggle').classList.toggle('on',showCast);el('toggle').textContent='Characters '+(showCast?'ON':'OFF');go(current)}DATA.forEach((a,i)=>{const b=document.createElement('button');b.textContent=a.id+' · '+a.en;b.onclick=()=>go(i);el('nav').append(b);const c=document.createElement('button');c.className='card';const im=document.createElement('img');im.src=a.thumb;im.alt=a.en;const cap=document.createElement('span');cap.textContent=a.id+' · '+a.en;c.append(im,cap);c.onclick=()=>{go(i);el('art').scrollIntoView({behavior:'smooth',block:'start'})};el('grid').append(c)});document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(current+1);if(e.key==='ArrowLeft')go(current-1)});go(0);</script></html>'''
 (O/'Environment_Approval_Gallery.html').write_text(html.replace('__DATA__',json.dumps(data,ensure_ascii=False)))

if __name__=='__main__':main()
