"""Two distinct original SVG prop proposals. Static and unapproved."""
from pathlib import Path
I='#45403B'
def cup(old,angle):
  # Angles are independent drawings, not a traced 3D model.
  body='#E6CBA0' if old else '#94BBD0';inner='#F3E3C3' if old else '#C5DCE3';dark='#AF9778' if old else '#668FA5'
  if angle=='front':
   handle=f'<path d="M205 103 Q245 96 246 132 Q246 161 206 166 L205 151 Q230 149 230 132 Q230 116 205 119Z" fill="{body}" stroke="{I}" stroke-width="4"/>'
   shape=f'<path d="M47 91 Q48 154 65 184 Q78 206 129 209 Q180 206 194 184 Q211 153 211 91Z" fill="{body}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="91" rx="82" ry="17" fill="{inner}" stroke="{I}" stroke-width="4"/><path d="M55 99 Q82 109 128 109 Q175 109 203 99" fill="none" stroke="{dark}" stroke-width="2"/>'
   crack=f'<path d="M84 110 l6 13 l-5 12 l8 10 l-4 16 l5 9" fill="none" stroke="#826F5B" stroke-width="2.4"/>' if old else ''
   pattern='' if old else '<path d="M67 176 Q129 190 191 176" fill="none" stroke="#D7ECED" stroke-width="4"/>'
  else:
   handle=f'<path d="M187 101 Q229 98 229 131 Q230 159 192 165 L191 151 Q214 148 214 133 Q214 117 188 118Z" fill="{body}" stroke="{I}" stroke-width="4"/>'
   shape=f'<path d="M57 85 Q51 149 71 180 Q83 198 129 201 Q173 198 190 177 Q205 147 200 85Z" fill="{body}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="85" rx="72" ry="22" fill="{inner}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="87" rx="59" ry="15" fill="#B59B78" opacity=".28"/>'
   crack=f'<path d="M84 108 l6 13 l-5 12 l8 10 l-4 16 l5 9" fill="none" stroke="#826F5B" stroke-width="2.4"/>' if old else ''
   pattern='' if old else '<path d="M74 174 Q126 188 187 173" fill="none" stroke="#D7ECED" stroke-width="4"/>'
  if not old:
   if angle=='front':
    handle=f'<path d="M191 104 Q230 98 231 132 Q231 160 195 165 L194 151 Q216 149 216 132 Q216 116 192 119Z" fill="{body}" stroke="{I}" stroke-width="4"/>'
    shape=f'<path d="M62 89 Q60 151 78 194 Q87 210 129 212 Q169 210 180 194 Q198 151 196 89Z" fill="{body}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="89" rx="67" ry="15" fill="{inner}" stroke="{I}" stroke-width="4"/>'
    pattern='<path d="M77 178 Q129 189 181 178" fill="none" stroke="#D7ECED" stroke-width="4"/>'
   else:
    handle=f'<path d="M181 102 Q219 98 219 130 Q219 157 187 162 L186 148 Q204 147 204 132 Q204 117 182 117Z" fill="{body}" stroke="{I}" stroke-width="4"/>'
    shape=f'<path d="M68 85 Q65 146 80 187 Q91 204 129 205 Q166 202 178 186 Q194 146 190 85Z" fill="{body}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="85" rx="61" ry="19" fill="{inner}" stroke="{I}" stroke-width="4"/><ellipse cx="129" cy="87" rx="49" ry="12" fill="#668FA5" opacity=".18"/>'
    pattern='<path d="M80 176 Q129 187 179 175" fill="none" stroke="#D7ECED" stroke-width="4"/>'
  return f'<g stroke-linejoin="round" stroke-linecap="round">{handle}{shape}{crack}{pattern}</g>' 
sections=[]
for i,(name,desc,old) in enumerate([('P01 · Old cracked cup','Memory object · cream / ochre',True),('P05 · New blue cup','Later tea cup · pale blue',False)]):
 x=50+i*760
 sections.append(f'<g transform="translate({x} 145)"><rect width="700" height="510" rx="20" fill="#FFF9EF"/><text x="28" y="48" font-family="Georgia,serif" font-size="27" fill="{I}">{name}</text><text x="30" y="78" font-family="sans-serif" font-size="15" fill="#687970">{desc}</text><g transform="translate(50 155)">{cup(old,"front")}</g><g transform="translate(374 155)">{cup(old,"threequarter")}</g><text x="177" y="406" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#687970">FRONT</text><text x="502" y="406" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#687970">THREE-QUARTER</text><text x="30" y="468" font-family="sans-serif" font-size="14" fill="#687970">{("Same crack and handle side · handoff between homes unresolved" if old else "Distinct shape &amp; colour · only one cup after transfer")}</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="730" viewBox="0 0 1600 730"><rect width="1600" height="730" fill="#EEE5D5"/><text x="50" y="62" font-family="Georgia,serif" font-size="39" fill="{I}">The two cups · continuity exploration</text><text x="52" y="97" font-family="sans-serif" font-size="16" fill="#687970">Original SVG prop studies · unapproved · no audio timing</text>{''.join(sections)}<text x="52" y="704" font-family="sans-serif" font-size="15" fill="#687970">P01 is not the new cup; directions remain unverified against the recording and these drawings are not final locked models.</text></svg>'''
Path('approvals/character_designs/tea_cup_continuity_study.svg').write_text(svg,encoding='utf8')
