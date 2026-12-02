"""Refine the owner's selected thumbnail 01 without changing its hook or cast."""
from pathlib import Path
from io import BytesIO
import json,hashlib,zipfile,xml.etree.ElementTree as ET
from PIL import Image
import cairosvg
import build_thumbnails as B
R,O=B.R,B.O/'thumbnail_01_improved';O.mkdir(exist_ok=True)

def build():
 root=ET.parse(next((R/'approvals/environment_redesign_v3/backgrounds').glob('E17-*.svg'))).getroot()
 # Remove duplicate background portrait/cups: a single foreground memory photo is intentional.
 for parent in list(root.iter()):
  for child in list(parent):
   if child.get('data-object') in ['P03-anwar-portrait','P01-cracked-memory-cup','P05-new-blue-cup','hero-prop-shelf']:parent.remove(child)
 stage=''.join(ET.tostring(x,encoding='unicode') for x in root)
 s=B.rect(0,0,1280,720,'#111d30')
 s+='<defs><clipPath id="right-stage"><path d="M655 0H1280V720H623Z"/></clipPath></defs>'
 s+=f'<g clip-path="url(#right-stage)"><g transform="scale({2/3})">{stage}</g>'+B.rect(620,0,660,720,'#4f2e27',opacity=.42)+'</g>'
 s+=B.rect(0,0,632,720,'#111c2e')
 # One flat diagonal transition creates focus without gradients, textures or a noisy poster effect.
 s+='<path d="M632 0H698L655 720H598Z" fill="#18253a"/>'
 # Larger mother face, genuinely distinct hurt/guilt faces and clean directional eye-lines.
 s+=B.actor('amena',771,329,1.35,'held_tears',blue=True,look=-1,nod=3)
 s+=B.actor('mitu',1091,239,1.65,'guilty','heart',look=-3,nod=3)
 # Vector type is reflowed/enlarged, not sharpened up from a raster.
 s+=B.rect(28,51,6,259,B.GOLD,3)
 s+=B.text('আম্মার বিয়েতে',53,156,105,B.CREAM,maxwidth=749,outline=6)
 s+=B.text('যাইনি আমি!',53,289,132,B.GOLD,maxwidth=723,outline=8)
 s+=B.tag('মায়ের দ্বিতীয় বিয়ে',53,343,549,color='#cf303f',size=39)
 # Two genuine memory symbols retained from selected concept, enlarged and uncluttered.
 s+=B.rect(0,668,625,52,'#0b1423')
 s+=B.photo(410,436,171,223)
 s+=B.cup(193,637,3.08)
 vector=B.svg(s);svg=O/'Thumbnail_01_Improved.svg';svg.write_text(vector)
 image=Image.open(BytesIO(cairosvg.svg2png(bytestring=vector.encode()))).convert('RGB')
 outputs=[]
 for width,height in [(1280,720),(1920,1080)]:
  im=Image.open(BytesIO(cairosvg.svg2png(bytestring=vector.encode(),output_width=width,output_height=height))).convert('RGB')
  p=O/f'Thumbnail_01_Improved_{width}x{height}.jpg';im.save(p,quality=97,subsampling=0,optimize=True)
  assert p.stat().st_size<2_000_000
  outputs.append({'file':p.name,'size':[width,height],'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 image.save(O/'Thumbnail_01_Improved_1280x720.png',optimize=True)
 # A real small-size export supports the mobile readability review; not an alternative design.
 image.resize((320,180),Image.Resampling.LANCZOS).save(O/'Mobile_Readability_Check_320x180.jpg',quality=94)
 manifest={'selectedOriginal':'01_Missed_Wedding.jpg','headlineUnchanged':'আম্মার বিয়েতে যাইনি আমি!','changes':['Larger, two-colour Bengali headline with stronger hierarchy','Mother face enlarged and character eye-lines refined','Brighter warm right-side wedding context against a cleaner navy text area','Removed duplicate background portrait/cups and tiny competing footer','Larger foreground cracked cup and single father portrait','Native vector rerender at both upload sizes; not a raster upscale'],'outputs':outputs,'status':'Editorial refinement, not measured CTR uplift; same film and plot; own V4 cast'}
 (O/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (O/'README.txt').write_text('''IMPROVED SELECTED THUMBNAIL 01\n\nSame approved concept/headline, refined typography, larger mother face, stronger warm/cool separation and less clutter. No competitor art or new story event added.\n\nRecommended upload: Thumbnail_01_Improved_1920x1080.jpg\nAlso supplied: 1280x720 JPG/PNG, editable self-contained SVG and 320x180 readability check. Both full-size JPGs are below 2 MB. The 1920 image is rerendered from vectors, not enlarged from the old JPG.\n\nOriginal five-thumbnail pack is preserved unchanged. Existing recommended video title/description/tags still apply. No view/CTR guarantee is made.\n''')
 z=O/'Thumbnail_01_Improved_Pack.zip'
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
  for p in sorted(O.iterdir()):
   if p.is_file() and p.suffix.lower() in ['.jpg','.png','.svg','.json','.txt']:archive.write(p,p.name)
 print(json.dumps(manifest,ensure_ascii=False,indent=2));print('ZIP',z.stat().st_size)
if __name__=='__main__':build()
