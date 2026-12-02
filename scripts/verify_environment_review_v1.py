"""Structural/render checks for the environment approval pack, not artistic approval."""
from pathlib import Path
import sys,json,re,hashlib
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
import build_environment_review_v1 as E
O=E.O
manifest=json.loads((O/'environment_manifest.json').read_text());coverage=json.loads((O/'shot_environment_map.json').read_text())
assert len(manifest)==27
assert set(coverage)=={f'S{i:02}' for i in range(1,85)}
assert set(n for a in E.SCENES for n in [x[0] for x in a['cast']])==set(E.ORDER)
checks=[]
for folder in ['svg','backgrounds']:
 files=list((O/folder).glob('*.svg'));assert len(files)==27,(folder,len(files))
 for f in files:
  text=f.read_text();root=ET.fromstring(text);ids=[x.attrib['id'] for x in root.iter() if 'id' in x.attrib]
  assert len(ids)==len(set(ids)),f
  assert all(x in ids for x in re.findall(r'url\(#([^\)]+)\)',text)),f
  assert not any(x in text for x in ['<image','linearGradient','radialGradient','href="http','href="file:']),f
  assert root.attrib['viewBox']=='0 0 1920 1080'
  E.cairosvg.svg2png(bytestring=text.encode(),output_width=480,output_height=270)
  checks.append({'file':f.relative_to(O).as_posix(),'xml':True,'unique_ids':True,'refs_resolved':True,'flat_vector_only':True,'rendered':True,'sha256':hashlib.sha256(text.encode()).hexdigest()})
# Day/night variants share structural geometry. Colours are intentionally different.
def geometry(s):
 root=ET.fromstring(E.svg({'environment':s}));return [(e.tag,{k:v for k,v in e.attrib.items() if k not in ['fill','stroke','stroke-width']}) for e in root.iter()]
assert geometry(E.house(False,False)['background'])==geometry(E.house(True,False)['background'])
assert geometry(E.veranda(False)['background'])==geometry(E.veranda(True)['background'])
assert geometry(E.living(False)['background'])==geometry(E.living(True)['background'])
# Source-specific checks for hero prop state.
assert E.shelf(1025,500,263,True,False) in E.veranda()['background']
assert E.shelf(1025,500,263,True,True) in E.veranda(post=True)['background']
assert E.shelf(1118,561,355,True,False) in E.photo_room('final')['background']
assert E.shelf(1118,561,355,True,True) in E.photo_room('return')['background']
assert 'sleeping-piu-fixture' not in (O/'backgrounds/E26-mitu-sleeping-area.svg').read_text()
assert 'sleeping-piu-fixture' in (O/'svg/E26-mitu-sleeping-area.svg').read_text()
# No film render artifact was created in this review package.
assert not list(O.rglob('*.mp4')) and not list(O.rglob('*.wav'))
result={'passed':True,'stages':27,'set_families':15,'panels_mapped':84,'svg_render_checks':54,'all_ten_character_designs_used':True,'shared_geometry_pairs':['house day/calm night','veranda day/night','living day/night'],'hero_prop_state_assertions':4,'video_rendered':False,'user_approval':'pending','checks':checks}
(O/'verification.json').write_text(json.dumps(result,indent=2));print({k:v for k,v in result.items() if k!='checks'})
