"""Authored full-dialogue acting direction; word-evidence anchors remain unlocked."""
from pathlib import Path
import json,re,hashlib
R=Path(__file__).resolve().parents[1];O=R/'production/full_film_v1'
rows=json.loads((O/'dialogue_word_evidence_v2.json').read_text())['rows']
# Exactly one authored emotion arc and physical beat per dialogue; never loop a universal wave.
D=[
('worried','affection','worried','Phone hand stays attached; free fingers gather sari end, then release.','toward empty courtyard'),
('guilty','worried','hurt','Avoid gaze; phone grip tightens on the excuse; shoulders settle at refusal.','window, then floor'),
('hurt','affection','affection','Absorb refusal, small accepting nod; palm turns toward food-storage direction.','courtyard, then domestic task'),
('curious','annoyed','pleading','Child steps beside father, looks up, opens empty palm without stamping.','father face and pocket'),
('affection','smile','affection','Bend toward child; indicate own pocket; wait for child to discover gift.','child, then pocket'),
('affection','determined','affection','Offer reassuring hand near daughter; gentle open palm toward doorway; no repetitive pointing.','daughter'),
('held_tears','worried','sad','Hold glasses bag carefully; touch weak temple through cloth, then offer it.','glasses bag, then daughter'),
('worried','curious','worried','Lean into phone slightly; free hand stops household work.','dark window'),
('sad','affection','affection','Listen to roof rain; turn softly to empty chair; blanket instruction gets a tiny nod.','roof, empty chair'),
('worried','pleading','worried','Gather sari at lap; pause before asking permission to speak.','phone, lowered eyes'),
('curious','worried','curious','Stop hand task; chin lifts a little, not a comic shock.','phone side'),
('worried','determined','worried','Steady breath, release clenched sari; finish without triumph.','phone side, then forward'),
('surprise','disbelief','hurt','Body stills before eyes widen; free hand drops, no huge flail.','unfocused middle distance'),
('awkward','thinking','worried','Name the shop with a restrained directional palm; count no facts on fingers.','courtyard/shop direction'),
('hurt','angry','disbelief','Lean forward on accusation; stop short of jabbing phone; jaw tension in silent gap.','phone, away'),
('hurt','sad','determined','Small lowered head, then raise chin to state eight years plainly.','lap, then phone side'),
('angry','hurt','worried','One emphatic free-hand beat, then defensive open palm; reduce motion as argument exhausts her.','phone side'),
('hurt','sad','determined','Touch empty chair once; open palm to large empty room; leave final question in stillness.','empty chair, doorway, then phone'),
('thinking','affection','determined','Sit near without crowding; one open hand invites consideration, no lecturing finger.','Mitu'),
('hurt','disbelief','worried','Turn to husband; hands gather in lap before question.','Mahbub'),
('thinking','determined','affection','Lean forward slightly; hand opens on mother as a person, then rests.','Mitu'),
('worried','annoyed','determined','Restless stance by work bed; phone hand fixed; free palm makes one money-related beat.','phone, then cramped room'),
('thinking','hurt','determined','Look down before asking last shared meal; head lifts to hold question.','floor, then phone side'),
('awkward','guilty','worried','Weight shifts once; rub back of neck with free hand and stop.','away from phone'),
('affection','shy','affection','Give respectful small nod at safe distance; do not reach for daughter.','Mitu'),
('shy','affection','determined','Touch glasses on head during self-deprecating memory; open hands for companionship; let them settle.','Mitu, brief Amena glance'),
('hurt','determined','hurt','Feet remain planted; restrained raised palm sets boundary; no aggressive approach.','Karim'),
('affection','determined','shy','Respect boundary with small nod; palm indicates veranda corner, not Anwar portrait replacement.','Mitu, veranda corner'),
('worried','pleading','hurt','Approach gently and stop; hands clasp loosely near sewing-machine table.','Mitu'),
('surprise','touched','worried','Turn fully to Shiuli; shoulders soften; a listening pause follows.','Shiuli'),
('sad','held_tears','afraid','Fingertips rest on old sewing-machine edge; stroke once; withdraw hand at fear of removal.','machine, then Mitu'),
('touched','determined','affection','Offer hand to Shiuli only after eye contact; settle beside machine.','Shiuli'),
('shy','affection','pleading','Lift blue sari edge to inspect pleats; small hopeful nod into phone.','blue sari, then phone side'),
('guilty','hurt','guilty','Averted eyes and small ambiguous nod; no reassuring smile.','down and away'),
('curious','worried','pleading','Child pauses play; looks up; toy remains held, not teleporting away.','Mitu'),
('awkward','sad','guilty','Crouch closer to child; avoid dismissive hand wave.','Piu, then down'),
('curious','hurt','pleading','Child head tilt, fingers hold mother sleeve lightly; question is sincere, not sarcastic.','Mitu'),
('surprise','touched','worried','Notice cracked cup from safe reach; stop hand before shelf; no cup relocation.','cracked cup, then Amena'),
('affection','determined','affection','Follow daughter gaze to old cup; tiny matter-of-fact nod.','cracked cup, then Mitu'),
('smile','affection','smile','Indicate NEW blue cup without picking up old one; small amused shoulder movement.','new blue cup, then Mitu'),
('annoyed','affection','annoyed','Turn to arriving Karim; free palm asks about chilies; no threatening gesture.','Karim and shopping bag'),
('surprise','embarrassed','shy','Inspect shopping bag, touch own forehead once; sheepish look toward Amena.','bag, then Amena'),
('annoyed','affection','smile','One short domestic scold; corners soften afterward, not rage.','Karim'),
('affection','determined','affection','Open passage for mother/daughter; take shop bag and step away after speech.','Mitu, then exit'),
('sad','held_tears','touched','Hold tea cloth still; gaze returns to memory cup; tiny private smile through grief.','old cup, then daughter'),
('worried','affection','determined','Set food down with table contact; offer without forcing; acknowledge portrait respectfully before leaving.','Amena, Mitu, then Anwar portrait'),
('touched','affection','smile','Inspect restored portrait with chin lifted; light fingertips on frame edge only.','restored Anwar portrait'),
('touched','relief','affection','Share portrait eyeline; small contented nod; hands lower after setting frame.','portrait, then Amena'),
('guilty','held_tears','touched','Carefully gather sari pleats with mother consent; lower eyes at apology; do not tug body.','sari pleats, then Amena'),
('touched','affection','relief','Offer sari edge into daughter hands; shoulders soften; allow a quiet shared beat.','Mitu'),
('affection','smile','affection','Turn toward tea service; offer fresh cup area, never automatically old memory cup.','Mitu, then tea tray'),
('smile','affection','relief','Small playful head tilt toward old cup; open palm accepts fresh tea; finish beside mother, not toward camera.','old cup, then Amena')
]
assert len(D)==len(rows)==52

def pages(text):
 # Sentence/clause boundaries first; fallback only at whitespace; preserve exact script words.
 chunks=re.split(r'(?<=[।?!,])\s+',text);out=[];cur=''
 for chunk in chunks:
  for word in chunk.split():
   if cur and len(cur)+len(word)+1>66:out.append(cur);cur=''
   cur=(cur+' '+word).strip()
  if cur and chunk and chunk[-1] in '।?!':out.append(cur);cur=''
 if cur:out.append(cur)
 assert ' '.join(out).split()==text.split(),(text,out)
 return out
out=[]
for r,d in zip(rows,D):
 pp=[];word=0
 for p in pages(r['scriptDialogue']):
  count=len(p.split());pp.append({'text':p,'scriptWordStart':word,'scriptWordEndExclusive':word+count,'audioStart':None,'audioEnd':None,'timingPolicy':'derive from corrected dialogue word boundaries; never equal-duration pagination'});word+=count
 out.append({'dialogueId':r['id'],'speaker':r['speaker'],'text':r['scriptDialogue'],'emotionArc':{'anticipation':d[0],'delivery':d[1],'settle':d[2]},'physicalActing':d[3],'gaze':d[4],'bubblePages':pp,'mouthPolicy':'Only assigned visible speaker. No narration lip sync. Other actors react silently. Portraits never talk.','nestedQuotePolicy':'Keep retelling with the visible retelling character, not a portrait or imagined offscreen respondent. A separate staged flashback would require explicit sub-dialogue direction.' if r['id'] in ['D018','D040','D045'] else None,'cameraPolicy':'Keep speaker head and bubble inside actual camera crop; bubble and pointer must avoid all visible faces including portraits.','evidenceProposal':{'start':r['proposedStart'],'end':r['proposedEnd'],'renderLocked':False},'directionAuthored':True,'animationImplemented':False})
result={'status':'full dialogue direction authored; not a completed animation or verified audio map','proofStyleUserApproved':True,'newApprovalGateRequired':False,'sourceScriptSha256':hashlib.sha256((R/'inputs/script.txt').read_bytes()).hexdigest(),'dialogueCount':len(out),'bubblePageCount':sum(len(d['bubblePages']) for d in out),'dialogues':out}
(O/'full_dialogue_direction_v1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('authored',len(out),'dialogues;',result['bubblePageCount'],'bubble pages; all exact-word preservation tests pass')
