"""Script-only preliminary dialogue spans: no audio timing, no locked attribution."""
import json
from pathlib import Path

# Paragraph numbers are one-based; quoted speech begins at the exact marker and
# runs to the end of its paragraph. Verify exact audio and attribution manually.
spans = [
 (4,'amena','মিতু, তুই'),(5,'mitu','না আম্মা।'),(6,'amena','আচ্ছা।'),
 (9,'rakib_child','আব্বা, আপার'),(10,'anwar','বোকা ছেলে'),(12,'anwar','মা রে,'),
 (13,'amena','মিতু, তোর আব্বার'),(16,'mitu','আম্মা, কারেন্ট'),(17,'amena','অন্ধকারে বইসা'),
 (18,'amena','মিতু, একটা কথা'),(19,'mitu','কী হইছে'),(20,'amena','আমি আবার বিয়া'),
 (21,'mitu','কী কইলা তুমি'),(22,'amena','বাজারে স্টেশনারির'),(23,'mitu','আব্বা মারা যাওয়ার পর তুমি'),
 (24,'amena','তোর আব্বা মারা গেছে'),(25,'mitu','আট বছর হইছে'),(26,'amena','বিকাশের টাকা'),
 (28,'mahbub','মিতু, ঠান্ডা'),(29,'mitu','তুমিও চাও'),(30,'mahbub','আমি কী চাই'),
 (31,'rakib_adult','আপা, আম্মারে'),(32,'mitu','রাকিব, তুই শেষ'),(33,'rakib_adult','আমি তো ঢাকায়'),
 (35,'karim','মিতু মা, ভালো'),(36,'karim','মা, তোমার আম্মারে'),(37,'mitu','আমার আব্বার জায়গা'),
 (38,'karim','আরে না মা'),(40,'shiuli','আপা, আপনারও'),(41,'mitu','তোমারও কষ্ট'),
 (42,'shiuli','আম্মা মারা যাওয়ার পর আব্বা'),(43,'mitu','ফালাইবো না শিউলি'),(45,'amena','মিতু, কালকে'),
 (46,'mitu','দেখি আম্মা'),(50,'piu','আম্মু, নানু'),(51,'mitu','নানুর নতুন সংসার'),
 (52,'piu','নতুন সংসার হইলে'),(56,'mitu','আম্মা, আব্বার কাপটা'),(57,'amena','রাখমু না ক্যান'),
 (58,'amena','এইটা তোর চাচার'),(60,'amena','শুনেন, বাজার'),(61,'karim','হায় হায়,'),
 (62,'amena','আপনারে দিয়া'),(64,'karim','মিতু মা, ভিতরে'),(66,'amena','তোর আব্বা যেদিন'),
 (68,'karim','আমেনা, কিছু খাইয়া'),(70,'amena','দ্যাখ, তোর আব্বারে'),(71,'mitu','হ আম্মা'),
 (72,'mitu','আম্মা, বিয়ের দিন'),(73,'amena','তখন পারিস নাই'),(74,'amena','চা খাবি মা'),
 (75,'mitu','খামু।')]
paragraphs=Path('inputs/script.txt').read_text(encoding='utf-8-sig').splitlines()
rows=[]
for i,speaker,marker in spans:
    text=paragraphs[i-1]
    if text.count(marker)!=1:
        raise ValueError(f'paragraph {i} marker not unique')
    offset=text.index(marker)
    rows.append({'paragraph':i,'speaker':speaker,'startCharacter':offset,
                 'endCharacterExclusive':len(text),'scriptDialogue':text[offset:],
                 'audioStartSec':None,'audioEndSec':None,
                 'status':'script-only; audio and speaker attribution unverified',
                 'reviewNote':'Nested memory: Amena reports Anwar’s words; choose treatment after listening.' if i==66 else
                   ('Rhetorical nested quote within Amena’s speech; do not invent a second speaker.' if i==26 else
                    ('Amena quotes Karim’s complaint; choose treatment after listening.' if i==58 else ''))})
out={'status':'DRAFT from script only; no audio alignment and no approved lip-sync',
     'policy':'Map direct dialogue to its character including single-narrator delivery; narration-only passages have no lip-sync.',
     'paragraphCount':len(paragraphs),'rows':rows}
Path('production/dialogue_script_draft.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Provisional script dialogue spans:',len(rows),'paragraphs:',len(paragraphs))
