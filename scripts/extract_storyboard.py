"""Preserve every source storyboard panel verbatim, without guessing audio times."""
from pathlib import Path
import json,re

source=Path('inputs/Maa_Arekti_Chair_Storyboard_Bengal_Lived_in_Motion.md')
s=source.read_text(encoding='utf-8')
start=s.index('# 6. Storyboard — sequence and shot plan')
end=s.index('# 7. Master continuity map',start)
body=s[start:end]
pattern=re.compile(r'^#### (S\d{2}) — (.+)$',re.M)
matches=list(pattern.finditer(body))
assert len(matches)==84, f'Expected 84 storyboard panels, found {len(matches)}'
expected=[f'S{i:02d}' for i in range(1,85)]
assert [m.group(1) for m in matches]==expected, 'Panel IDs are incomplete or out of order'
out=[]
for i,m in enumerate(matches):
    section=body[m.end():matches[i+1].start() if i+1<len(matches) else len(body)]
    section=re.split(r'^### SEQUENCE |^## ACT |^---\s*$',section,flags=re.M)[0].strip()
    out.append({'shotId':m.group(1),'title':m.group(2).strip(),'sourceText':section,'audioStartSec':None,'audioEndSec':None,'startFrame':None,'endFrame':None,'timingStatus':'not-aligned'})
p=Path('production/storyboard_panels.json');p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Preserved',len(out),'panels; no timings fabricated')
