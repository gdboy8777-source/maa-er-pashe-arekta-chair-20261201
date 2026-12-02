"""Original black-and-white line-art study informed by user-provided style references.
No reference image or traced asset is embedded. Exploratory, not a finished rig.
"""
from pathlib import Path
I='#20201e'; WHITE='#fffcf7'

def head(who,mood='neutral'):
    # Drawn independently; different head shapes and hair silhouettes distinguish the two.
    if who=='mitu':
        back=f'<path d="M30 74 Q20 43 36 25 Q53 7 80 8 Q111 8 124 34 Q133 49 129 80 L122 107 Q110 115 77 117 Q43 115 33 104Z" fill="{I}" stroke="{I}" stroke-width="3"/><path d="M124 75 Q139 79 139 94 Q138 108 127 111Z" fill="{I}"/>'
        face=f'<path d="M35 62 Q34 30 77 29 Q119 30 122 62 L122 87 Q122 113 105 125 Q78 143 51 125 Q36 114 35 88Z" fill="{WHITE}" stroke="{I}" stroke-width="3.4"/>'
        hair=f'<path d="M34 62 Q29 31 51 18 Q72 4 98 15 Q121 22 123 53 Q104 45 91 31 Q76 49 34 62Z" fill="{I}"/>'
        ornament=f'<circle cx="35" cy="91" r="3" fill="{WHITE}" stroke="{I}" stroke-width="2"/><circle cx="122" cy="91" r="3" fill="{WHITE}" stroke="{I}" stroke-width="2"/>'
    else:
        back=f'<path d="M27 73 Q21 38 42 22 Q62 6 87 10 Q117 10 127 39 Q136 58 127 96 L119 106 Q104 115 76 116 Q42 115 31 103Z" fill="{I}" stroke="{I}" stroke-width="3"/><path d="M117 55 Q141 52 143 75 Q143 91 125 94Z" fill="{I}"/>'
        face=f'<path d="M34 65 Q36 34 78 32 Q119 34 123 65 L122 89 Q120 116 99 126 Q77 137 53 126 Q34 115 33 88Z" fill="{WHITE}" stroke="{I}" stroke-width="3.4"/>'
        hair=f'<path d="M33 64 Q30 30 52 19 Q66 12 79 15 Q80 25 83 30 Q97 15 111 25 Q122 34 123 56 Q101 49 84 34 Q62 56 33 64Z" fill="{I}"/><path d="M47 34 q9 -9 18 -10 M96 25 q12 1 19 11" fill="none" stroke="{WHITE}" stroke-width="2"/>'
        ornament=f'<path d="M51 89 q5 3 9 1 M100 89 q5 2 9 -1" fill="none" stroke="{I}" stroke-width="1.3"/><circle cx="33" cy="91" r="3.5" fill="{WHITE}" stroke="{I}" stroke-width="2"/><circle cx="123" cy="91" r="3.5" fill="{WHITE}" stroke="{I}" stroke-width="2"/>'
    if mood=='sad':
       brows='<path d="M49 67 q7 -5 14 -3 M92 64 q7 -2 14 3"/>';eyes='<path d="M51 76 q6 5 12 0 M92 76 q6 5 12 0"/>';mouth='<path d="M69 108 q8 -5 17 0"/>'
    elif mood=='happy':
       brows='<path d="M49 67 q7 -3 14 0 M92 67 q7 -3 14 0"/>';eyes='<path d="M51 76 q6 -6 12 0 M92 76 q6 -6 12 0"/>';mouth='<path d="M68 103 Q78 115 88 102"/>'
    elif mood=='surprise':
       brows='<path d="M49 62 q7 -5 14 -3 M92 59 q8 -2 14 3"/>';eyes='<circle cx="57" cy="75" r="3" fill="#20201e" stroke="none"/><circle cx="98" cy="75" r="3" fill="#20201e" stroke="none"/>';mouth='<ellipse cx="78" cy="105" rx="5" ry="7"/>'
    else:
       brows='<path d="M49 66 q7 -3 14 0 M92 66 q7 -3 14 0"/>';eyes='<circle cx="57" cy="76" r="2.8" fill="#20201e" stroke="none"/><circle cx="98" cy="76" r="2.8" fill="#20201e" stroke="none"/>';mouth='<path d="M69 104 Q78 108 87 103"/>'
    features=f'<g fill="none" stroke="{I}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">{brows}{eyes}<path d="M78 76 q-5 12 -3 15 q2 2 7 0"/>{mouth}</g>'
    return back+face+hair+ornament+features

def body(who):
    if who=='mitu':
      cloth=f'''<path d="M42 172 Q57 155 69 155 L94 155 Q111 157 122 176 L131 284 Q86 298 28 284 L36 179Z" fill="{WHITE}" stroke="{I}" stroke-width="3.5"/>
      <path d="M45 165 Q56 158 62 157 Q76 178 91 181 Q104 177 110 159 L121 167 Q113 191 92 199 Q68 193 45 178Z" fill="#D9D8D2" stroke="{I}" stroke-width="2.6"/>
      <path d="M106 162 Q114 161 121 168 Q116 199 125 253 L128 276 Q119 280 111 277 L106 229 Q109 195 102 180Z" fill="#D9D8D2" stroke="{I}" stroke-width="2.5"/>
      <path d="M43 283 L44 340 Q52 345 66 341 L77 300 L88 341 Q100 345 113 340 L112 283" fill="{WHITE}" stroke="{I}" stroke-width="3.5"/>
      <path d="M45 340 L43 356 Q42 363 34 366 L34 371 H66 V341 M89 341 L89 358 Q86 365 81 367 L81 371 H114 L113 340" fill="{WHITE}" stroke="{I}" stroke-width="3.2"/>'''
    else:
      cloth=f'''<path d="M41 172 Q55 157 69 157 L94 157 Q114 158 123 178 L133 281 L129 338 Q79 349 27 338 L25 284 L34 180Z" fill="{WHITE}" stroke="{I}" stroke-width="3.5"/>
      <path d="M41 165 Q55 158 64 156 Q74 177 91 181 Q104 175 110 158 L123 171 Q113 197 91 203 Q63 196 41 179Z" fill="#D9D8D2" stroke="{I}" stroke-width="2.6"/>
      <path d="M109 164 Q117 163 123 171 Q116 208 126 253 L128 326 Q85 337 38 326 L38 316 Q80 323 111 313 L108 253 Q101 203 104 185Z" fill="#D9D8D2" stroke="{I}" stroke-width="2.6"/>
      <path d="M63 222 Q70 267 69 310 M83 225 Q88 270 85 314 M100 224 Q104 267 102 312" fill="none" stroke="{I}" stroke-width="1.6"/>
      <path d="M47 339 L47 358 Q45 364 37 367 V371 H68 L69 341 M91 341 L91 359 Q89 366 83 367 V371 H115 L114 340" fill="{WHITE}" stroke="{I}" stroke-width="3.2"/>'''
    return f'''<g stroke-linecap="round" stroke-linejoin="round">
      <path d="M48 170 Q29 174 24 189 L15 221 Q13 228 19 230 Q24 231 27 224 L43 199 M117 171 Q131 175 137 189 L145 220 Q147 228 141 230 Q136 231 133 225 L116 198" fill="{WHITE}" stroke="{I}" stroke-width="3.5"/>{cloth}
      <path d="M69 130 L68 158 Q77 166 89 158 L89 129Z" fill="{WHITE}" stroke="{I}" stroke-width="3"/>{head(who)}
      <path d="M15 222 Q10 224 10 230 L10 238 Q10 241 13 241 L15 235 L15 242 Q16 245 18 243 L20 235 L21 242 Q23 244 24 241 L26 231 Q26 227 22 225 M137 224 Q133 226 133 231 L135 241 Q136 244 138 241 L138 235 L141 242 Q143 244 145 241 L145 235 L148 240 Q150 241 150 238 L149 230 Q148 225 145 223" fill="{WHITE}" stroke="{I}" stroke-width="2.4"/>
      </g>'''

cards=[]
for idx,who in enumerate(['mitu','amena']):
 x=48+idx*776
 expressions=[]
 for n,(key,label) in enumerate([('neutral','NEUTRAL'),('sad','SAD'),('happy','WARM'),('surprise','SURPRISED')]):
  xx=290+(n%2)*184;yy=128+(n//2)*178
  expressions.append(f'<g transform="translate({xx} {yy})"><rect width="166" height="154" rx="10" fill="#F8F7F2"/><g transform="translate(22 4) scale(.77)">{head(who,key)}</g><text x="83" y="146" font-family="sans-serif" font-size="11" letter-spacing="1.4" text-anchor="middle" fill="#77766F">{label}</text></g>')
 cards.append(f'<g transform="translate({x} 128)"><rect width="730" height="544" rx="16" fill="#FFFEFA" stroke="#E2E1D9" stroke-width="2"/><text x="25" y="44" font-family="Georgia,serif" font-size="30" fill="{I}">{who.title()}</text><text x="25" y="70" font-family="sans-serif" font-size="13" fill="#77766F">ORIGINAL LINE-ART STUDY</text><path d="M25 477 H262" stroke="#D4D3CB" stroke-width="2"/><ellipse cx="144" cy="477" rx="93" ry="8" fill="#EEEDE7"/><g transform="translate(48 83) scale(1.05)">{body(who)}</g>{"".join(expressions)}<text x="290" y="75" font-family="sans-serif" font-size="13" letter-spacing="1.5" fill="#77766F">FACE ACTING EXPLORATION</text><text x="28" y="518" font-family="sans-serif" font-size="13" fill="#77766F">Full-body proportions and clothing are still in exploration.</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 800" width="1600" height="800"><rect width="1600" height="800" fill="#F1F0EA"/><text x="52" y="58" fill="{I}" font-family="Georgia,serif" font-size="36">Minimal ink · character direction</text><text x="54" y="92" fill="#73736D" font-family="sans-serif" font-size="16">New original drawings informed by the references: simple lines, clear silhouette, expressive features</text>{''.join(cards)}<text x="52" y="748" fill="#73736D" font-family="sans-serif" font-size="16">Unapproved study · static, not lip-synced or animated · monochrome for style review</text></svg>'''
Path('approvals/character_designs/minimal_ink_mitu_amena.svg').write_text(svg,encoding='utf8')
