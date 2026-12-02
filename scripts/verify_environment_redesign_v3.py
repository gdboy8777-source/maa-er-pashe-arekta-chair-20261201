"""Independent checks against saved V3 outputs. Not a substitute for artistic approval."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json,re,hashlib,sys
sys.path.insert(0,str(Path(__file__).parent))
import build_environment_review_v1 as E
R=E.ROOT;O=R/'approvals/environment_redesign_v3';OLD=R/'approvals/environment_colour_review_v2'
manifest=json.loads((O/'environment_manifest.json').read_text());coverage=json.loads((O/'shot_environment_map.json').read_text())
assert len(manifest)==27 and len({a['family'] for a in manifest})==15
assert set(coverage)=={f'S{i:02}' for i in range(1,85)}
assert set(x for a in manifest for x in a['characters'])==set(E.ORDER)
roots={};checks=[]
def tag(e):return e.tag.rsplit('}',1)[-1]
def geo(e):return [(tag(x),{k:v for k,v in x.attrib.items() if k not in ['fill','stroke','stroke-width']}) for x in e.iter()]
def obj(rt,name):return [x for x in rt.iter() if x.get('data-object')==name]
def ident(rt,key):return next(x for x in rt.iter() if x.get('id')==key)
for a in manifest:
 sid=a['id'];roots[sid]={}
 for folder,key in [('svg','cast'),('backgrounds','empty')]:
  path=O/a['svg' if key=='cast' else 'background_svg'];s=path.read_text();rt=ET.fromstring(s);roots[sid][key]=rt
  assert rt.get('viewBox')=='0 0 1920 1080'
  ids=[x.get('id') for x in rt.iter() if x.get('id')];assert len(ids)==len(set(ids)),path
  assert all(x in ids for x in re.findall(r'url\(#([^\)]+)\)',s)),path
  assert not any(tag(x) in ['image','filter','linearGradient','radialGradient','text'] for x in rt.iter()),path
  assert not re.search(r'(?:href|src)=[\'"](?:http|file):',s),path
  E.cairosvg.svg2png(bytestring=s.encode(),output_width=768,output_height=432)
  assert 'sleeping-piu-fixture' not in s if key=='empty' else True
  checks.append({'file':str(path.relative_to(O)),'xml_ids_refs_flat_vector_render':True,'sha256':hashlib.sha256(s.encode()).hexdigest()})
 old=ET.parse(OLD/a['svg']).getroot()
 assert ET.tostring(ident(old,'character-fit-fixtures'))==ET.tostring(ident(roots[sid]['cast'],'character-fit-fixtures')),sid
 # A structural redesign cannot simply be the previous geometry with new colours.
 oldbg=ET.parse(OLD/a['background_svg']).getroot()
 assert geo(oldbg)!=geo(roots[sid]['empty']),sid
 assert a['research_quota_met'] is False # Candidate counts are not certified relevant references.
# Sleeping child source is unmodified, despite the new bedroom around it.
a=ET.parse(OLD/'svg/E26-mitu-sleeping-area.svg').getroot()
assert ET.tostring(ident(a,'sleeping-piu-fixture'))==ET.tostring(ident(roots['E26']['cast'],'sleeping-piu-fixture'))
# Calm day/night house: identical structural coordinates; weather adds marks but never moves house.
assert geo(ident(roots['E03']['empty'],'background'))==geo(ident(roots['E25']['empty'],'background'))
for name in ['window','door','wooden-chair','hand-tubewell']:
 for sid in ['E08','E13','E25']:
  assert [geo(x) for x in obj(roots['E03']['empty'],name)]==[geo(x) for x in obj(roots[sid]['empty'],name)],(sid,name)
# Same-room variants retain domestic architectural anchors.
for baseline,variants in [('E04',['E14','E17','E23','E27']),('E10',['E11','E18']),('E19',['E20','E24'])]:
 for sid in variants:
  for name in ['window','door']:
   assert [geo(x) for x in obj(roots[baseline]['empty'],name)]==[geo(x) for x in obj(roots[sid]['empty'],name)],(sid,name)
# Original prop artwork and newly designed placement remain consistent within each axis.
for baseline,variants in [('E04',['E14','E17','E23','E27']),('E19',['E20','E24'])]:
 for sid in variants:
  assert [ET.tostring(x) for x in obj(roots[baseline]['empty'],'P01-cracked-memory-cup')]==[ET.tostring(x) for x in obj(roots[sid]['empty'],'P01-cracked-memory-cup')],sid
for sid in ['E04','E14','E17','E03','E08','E05','E10','E18']:
 assert not obj(roots[sid]['empty'],'P05-new-blue-cup'),sid
for sid in ['E19','E20','E23','E24','E27']:
 assert len(obj(roots[sid]['empty'],'P05-new-blue-cup'))==1,sid
assert len(obj(roots['E02']['cast'],'P01-cracked-memory-cup'))==1
assert len(obj(roots['E02']['empty'],'P01-cracked-memory-cup'))==1 # Empty means no cast, not removal of story props.
result={'passed':True,'stages':27,'families':15,'panels':84,'svg_render_checks':54,'exact_character_overlays':27,'sleeping_piu_exact':True,'same_house_and_room_anchor_checks':True,'selected_hero_prop_checks':True,'all_story_continuity_certified':False,'research_quota_met':False,'structural_redesign_not_recolour':True,'approval':'pending','checks':checks}
assert not list(O.rglob('*.mp4')) and not list(O.rglob('*.wav'))
(O/'independent_verification.json').write_text(json.dumps(result,indent=2));print({k:v for k,v in result.items() if k!='checks'})
