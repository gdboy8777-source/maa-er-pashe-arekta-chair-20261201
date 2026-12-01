"""Create an unaligned semantic coverage outline, never an edit timeline."""
import hashlib,json
from pathlib import Path
ranges=[
 ('Opening and interrupted call',1,8,1,7,'Mitu washes the old cup; Amena phones; tension is hidden behind care.'),
 ('The small shop and childhood gifts',9,12,8,11,'Anwar’s quiet affection; Rakib discovers a chocolate.'),
 ('Wedding farewell and hospital loss',13,17,12,14,'Anwar promises a place to return; hospital glasses hold grief.'),
 ('The household scatters',18,20,15,16,'The shop is sold, family moves away and visits thin out.'),
 ('Rain and ordinary care',21,23,16,17,'Mitu asks about power; Amena listens to rain and reminds her to cover Piu.'),
 ('Eight years and the proposal',24,32,18,26,'Amena names loneliness; Mitu resists the idea of remarriage.'),
 ('Departure and family calls',33,38,27,34,'Mitu leaves, talks to Mahbub and Rakib, and recognises her own absence.'),
 ('Meeting Karim',39,42,35,39,'Karim makes space for Anwar’s memory; Mitu is not yet ready.'),
 ('Shiuli and shared fear',43,46,40,44,'A sewing machine and the cracked cup connect two daughters’ fears.'),
 ('Wedding and silence',47,52,45,49,'The blue sari request goes unanswered; the marriage and distance follow.'),
 ('Piu asks a question',53,55,50,53,'A child’s question makes Mitu reconsider.'),
 ('Returning to the house',56,64,54,63,'The photo and cups remain; Amena welcomes them; Karim and Amena tease.'),
 ('Anwar’s anniversary',65,71,64,69,'Karim makes room for remembrance; a shared memory and quiet care.'),
 ('The reframed photograph',72,75,70,71,'Mother and daughter take the damaged frame to market.'),
 ('The blue sari and tea',76,80,72,76,'Mitu fixes the pallu and receives tea in the new cup.'),
 ('Acceptance and the chair',81,84,77,78,'Anwar remains in the photograph; Amena continues living, with room for another chair.')]
panels=json.loads(Path('production/storyboard_panels.json').read_text(encoding='utf8'))
source=Path('inputs/script.txt').read_bytes(); paras=source.decode('utf-8-sig').splitlines()
seen=[];covered=set();rows=[]
for name,a,b,p,q,description in ranges:
 seen+=list(range(a,b+1));covered.update(range(p,q+1))
 rows.append({'name':name,'scriptParagraphStart':p,'scriptParagraphEnd':q,
 'shots':[f'S{x:02d}' for x in range(a,b+1)],'semanticSummary':description,
 'audioStartSec':None,'audioEndSec':None,'timingStatus':'not-aligned',
 'note':'Paragraph references overlap where a scene crosses a paragraph. Coverage is approximate, not a shot-to-sentence alignment.'})
assert seen==list(range(1,len(panels)+1)) and covered==set(range(1,len(paras)+1))
for i,x in enumerate(panels,1):assert x['shotId']==f'S{i:02d}'
obj={'status':'unreviewed script/storyboard coverage outline; not audio timing',
     'sourceScriptSha256':hashlib.sha256(source).hexdigest(),
     'scriptParagraphCount':len(paras),'storyboardPanelCount':len(panels),'sequences':rows}
Path('production/sequence_outline_unaligned.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Unaligned sequences:',len(rows),'all paragraphs and panels accounted for')
