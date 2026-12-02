"""Five original code/SVG thumbnails using the film's own locked V4 cast.
Reference influence: bold Bengali hierarchy and expressive story hooks, not copied channel artwork.
Run with film Python dependencies, from any cwd. Final text is vector paths (no font dependency).
"""
from pathlib import Path
from io import BytesIO
import sys,math,json,hashlib,zipfile,re
from PIL import Image,ImageDraw
import cairosvg,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'scripts'));sys.path.insert(0,str(R/'vendor/reference-assets/src'))
import build_environment_review_v1 as E
import animation as A
import models as M
INK='#191d25';GOLD='#ffda54';CREAM='#fff5dc';RED='#c92f39'
font=TTFont(R/'vendor/reference-assets/assets/fonts/NotoSansBengali.ttf');font=instantiateVariableFont(font,{'wght':900,'wdth':88},inplace=True)
b=BytesIO();font.save(b);hfont=hb.Font(hb.Face(b.getvalue()));hb.ot_font_set_funcs(hfont);gs=font.getGlyphSet();order=font.getGlyphOrder();upm=font['head'].unitsPerEm

def shape(text):
 buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties();hb.shape(hfont,buf)
 return buf

def measure(text,size):return sum(p.x_advance for p in shape(text).glyph_positions)*size/upm

def text(line,x,baseline,size=88,color=GOLD,maxwidth=None,outline=7,center=False):
 if maxwidth:size=min(size,size*maxwidth/max(1,measure(line,size)))
 buf=shape(line);advance=sum(p.x_advance for p in buf.glyph_positions);scale=size/upm
 if center:x-=advance*scale/2
 frag='';xx=0
 for glyph,pos in zip(buf.glyph_infos,buf.glyph_positions):
  pen=SVGPathPen(gs);gs[order[glyph.codepoint]].draw(pen)
  frag+=f'<path transform="translate({xx+pos.x_offset} {pos.y_offset})" d="{pen.getCommands()}"/>';xx+=pos.x_advance
 # Stroke first, then paint flat fill: smooth, readable Bengali conjuncts at phone size.
 transform=f'translate({x:.2f} {baseline:.2f}) scale({scale} {-scale})'
 s=(f'<g transform="{transform}" fill="{INK}" stroke="{INK}" stroke-width="{outline/scale}" stroke-linejoin="round">{frag}</g>' if outline else '')
 s+=f'<g transform="{transform}" fill="{color}" stroke="none">{frag}</g>'
 return s

def rect(x,y,w,h,c,rad=0,opacity=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}" opacity="{opacity}"/>'
def tag(line,x,y,w,color=RED,size=31):
 return rect(x+3,y+5,w,57,'#10131a',10,.5)+rect(x,y,w,57,color,10)+text(line,x+w/2,y+39,size,CREAM,maxwidth=w-32,outline=0,center=True)

def bg(code,shade='#101a2d',opacity=.5):
 import xml.etree.ElementTree as ET
 root=ET.parse(next((R/'approvals/environment_redesign_v3/backgrounds').glob(code+'-*.svg'))).getroot()
 # Preserve geometry as nested vectors, not a compressed screenshot or external image.
 body=''.join(ET.tostring(x,encoding='unicode') for x in root)
 return f'<g transform="scale({2/3})">{body}</g>'+rect(0,0,1280,720,shade,opacity=opacity)

def actor(n,x,top,k,emotion,pose='rest',blue=False,look=0,nod=0):
 M.CURRENT=M.C[n];g=top+(569-86)*k
 s=A.actor(n,1.1,x,ground=g,scale=k,poses=A.POSES[pose],emotion=emotion,look=look,nod=nod,isblink=False,ident='thumb-'+n)
 if blue:s=s.replace('#657653','#527f9b').replace('#48563e','#35556f').replace('#344633','#314858')
 return '<g stroke="#332f30" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'+s+'</g>'

def photo(x,y,w=150,h=195,memorial=False):
 return '<g stroke="#332f30" stroke-width="2.5">'+E.photo(x,y,w,h,new=True,garland=memorial)+'</g>'

def cup(x,y,k=2.4,blue=False):
 return '<g stroke="#332f30" stroke-width="2.5">'+E.cup(x,y,k,blue=blue,crack=not blue)+'</g>'

def chair(x,y,k=.85):
 return '<g stroke="#332f30" stroke-width="2.5">'+E.chair(x,y,k)+'</g>'

def svg(body):
 return '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">'+body+'</svg>'

def build():
 designs=[]
 # 1. The actual first-person hook: refusal vs an isolated blue-sari mother.
 s=bg('E17','#101b32',.68)+rect(0,0,688,720,'#111b2b',opacity=.67)
 s+=rect(39,47,8,272,GOLD,4)
 s+=actor('amena',790,353,1.12,'held_tears',blue=True,look=-2,nod=4)
 s+=actor('mitu',1090,269,1.58,'guilty','heart',look=-3,nod=4)
 s+=text('আম্মার বিয়েতে',67,156,85,maxwidth=641)+text('যাইনি আমি!',67,273,106,maxwidth=630)
 s+=tag('মায়ের দ্বিতীয় বিয়ে',68,326,441)
 s+=photo(393,447,135,177)+cup(170,620,2.55)
 s+=text('অভিমান, নাকি ভুল?',64,680,34,CREAM,maxwidth=570,outline=2)
 designs.append(('01_Missed_Wedding',s,'আম্মার বিয়েতে যাইনি আমি!','Primary recommendation: truthful first-person conflict, clear topic and two distinct emotional faces.'))
 # 2. Memory versus fear of replacement. Anwar is a static portrait, never a new actor.
 s=bg('E20','#132c30',.62)+rect(0,0,672,720,'#102629',opacity=.65)
 s+=actor('mitu',817,317,1.23,'disbelief','open',look=2,nod=-3)
 s+=actor('karim',1118,315,1.28,'awkward','heart',look=-2,nod=2)
 s+=text('বাবার জায়গায়',48,147,91,maxwidth=684)+text('অন্য কেউ?',48,265,110,maxwidth=632)
 s+=tag('মায়ের নতুন সংসার',52,314,462)
 s+=photo(82,416,155,205)+chair(444,657,.75)
 # A question, not a claim that Karim actually replaced Anwar.
 s+=text('স্মৃতি কি মুছে যায়?',46,697,34,CREAM,maxwidth=600,outline=2)
 designs.append(('02_Fathers_Place',s,'বাবার জায়গায় অন্য কেউ?','Curiosity hook; portrait plus ordinary empty chair, not a false replacement claim.'))
 # 3. A marriage announcement conflict, staged as a three-person reaction tableau.
 s=bg('E04','#4c1825',.62)+rect(0,0,1280,320,'#241a25',opacity=.83)
 s+=actor('mitu',307,356,1.36,'angry','open',look=3,nod=-4)
 s+=actor('amena',832,359,1.24,'held_tears',blue=True,look=-2,nod=4)
 s+=actor('karim',1125,371,1.14,'shy','rest',look=-2,nod=3)
 s+=text('মা আবার',45,128,104,CREAM,maxwidth=680)+text('বিয়ে করবে?!',45,267,124,GOLD,maxwidth=1045)
 s+=tag('আব্বাকে ভুলে গেলে?',45,641,560,size=35)
 designs.append(('03_Remarriage_Shock',s,'মা আবার বিয়ে করবে?!','Most confrontational variant; the daughter questions the mother, with no fabricated violence or tears.'))
 # 4. A warmer, prop-led alternative; both cups are genuinely central to the ending.
 s=bg('E27','#ebcf97',.23)+rect(0,0,684,720,'#f0dcb0',opacity=.91)
 s+=actor('amena',828,356,1.17,'affection','heart',look=-2,nod=2)
 s+=actor('mitu',1111,335,1.23,'touched','heart',look=-2,nod=3)
 s+=text('আব্বার কাপটা',43,145,90,'#fff3cf',maxwidth=700,outline=8)+text('এখনও আছে!',43,267,109,GOLD,maxwidth=690,outline=8)
 s+=tag('পুরোনো স্মৃতি, নতুন সংসার',46,326,606,size=31)
 s+=rect(0,617,685,103,'#8c6842',opacity=.87)
 s+=cup(198,625,3.5)+cup(488,625,3.4,blue=True)
 designs.append(('04_Two_Cups',s,'আব্বার কাপটা এখনও আছে!','Emotional/prop-led alternative, featuring the genuine cracked-memory/new-blue-cup contrast.'))
 # 5. The actual title and resolution: new company does not erase the portrait.
 s=bg('E24','#244438',.48)+rect(0,0,1280,307,'#122e29',opacity=.91)
 s+=photo(74,425,142,185)
 s+=chair(393,668,.78)+chair(591,668,.78)
 s+=actor('amena',843,343,1.24,'affection','heart',blue=True,look=2,nod=2)
 s+=actor('karim',1133,345,1.22,'affection','rest',look=-2,nod=2)
 s+=text('মায়ের পাশে',44,135,103,CREAM,maxwidth=850)+text('আরেকটা চেয়ার',44,268,116,GOLD,maxwidth=1167)
 s+=tag('এক হৃদয়ছোঁয়া বাংলা গল্প',251,334,504,size=28)
 designs.append(('05_Another_Chair',s,'মায়ের পাশে আরেকটা চেয়ার','Story-title/brand variant: Anwar in the portrait, mother living, another ordinary chair.'))
 manifest=[];contact=Image.new('RGB',(1280,405*3),'#171c25');dr=ImageDraw.Draw(contact)
 for i,(name,body,headline,note) in enumerate(designs):
  vector=svg(body);(O/(name+'.svg')).write_text(vector)
  im=Image.open(BytesIO(cairosvg.svg2png(bytestring=vector.encode()))).convert('RGB')
  im.save(O/(name+'.jpg'),quality=95,subsampling=0,optimize=True)
  assert (O/(name+'.jpg')).stat().st_size<2_000_000
  thumb=im.resize((640,360),Image.Resampling.LANCZOS);x=i%2*640;y=i//2*405;contact.paste(thumb,(x,y));dr.text((x+20,y+373),f'{i+1:02}  {name[3:]}',fill='#fff3d2')
  manifest.append({'id':i+1,'file':name+'.jpg','editable':name+'.svg','headline':headline,'size':[1280,720],'bytes':(O/(name+'.jpg')).stat().st_size,'sha256':hashlib.sha256((O/(name+'.jpg')).read_bytes()).hexdigest(),'editorialNote':note})
 contact.save(O/'All_5_Thumbnails_Review.jpg',quality=92)
 (O/'manifest.json').write_text(json.dumps({'status':'Original code/SVG artwork using own cast; no competitor characters, logos or copied layouts','thumbnails':manifest,'recommendedFirstTest':1,'alternativeDramaTest':3},ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':build()
