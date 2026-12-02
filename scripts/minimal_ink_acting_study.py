"""Original static gesture studies; no references copied or timing implied."""
from pathlib import Path
from minimal_ink_character_study import head,I,WHITE

def mitu_cup():
 return f'''<g stroke="{I}" stroke-linecap="round" stroke-linejoin="round">
 <path d="M48 250 L48 265 Q47 268 41 268 L41 272 H67 L68 251 M92 251 L92 265 Q91 268 85 268 L85 272 H112 L111 250" fill="{WHITE}" stroke-width="3.2"/>
 <path d="M42 148 Q53 135 70 136 L94 136 Q110 137 121 152 L131 251 Q85 265 32 251 L32 172 Q34 156 42 148Z" fill="{WHITE}" stroke-width="3.5"/>
 <path d="M46 145 Q60 137 65 137 Q78 156 91 160 Q105 155 112 140 L121 151 Q112 172 91 176 Q67 170 46 157Z" fill="#D9D8D2" stroke-width="2.4"/>
 <path d="M109 143 Q118 144 121 151 Q118 181 125 231 L128 250 Q117 253 110 249 L107 211 Q109 183 103 162Z" fill="#D9D8D2" stroke-width="2.4"/>
 <path d="M42 159 Q29 170 32 189 Q33 210 58 214 L78 209 M116 160 Q129 168 129 182 Q130 197 111 208 L101 210" fill="none" stroke-width="9"/><path d="M42 159 Q29 170 32 189 Q33 210 58 214 L78 209 M116 160 Q129 168 129 182 Q130 197 111 208 L101 210" fill="none" stroke="{WHITE}" stroke-width="5"/>
 <path d="M78 195 H105 L102 217 Q91 223 80 217Z" fill="{WHITE}" stroke-width="2.7"/><path d="M105 199 Q116 197 115 206 Q114 212 104 212 M82 196 l7 8 l-3 5" fill="none" stroke-width="2"/>
 <path d="M76 205 q4 -4 7 1 l3 8 q-1 4 -5 3 l-5 -4 M105 205 q-5 -4 -7 1 l-3 8 q1 4 5 3 l5 -4" fill="{WHITE}" stroke-width="2.6"/>
 <g transform="translate(5 10) rotate(-5 78 70)">{head('mitu','sad')}</g>
 </g>'''
def amena_seated():
 return f'''<g stroke="{I}" stroke-linecap="round" stroke-linejoin="round">
 <path d="M27 150 H36 V256 H27 M132 150 H141 V256 H132 M27 150 Q84 139 141 150 M32 233 H136" fill="none" stroke-width="5"/>
 <path d="M45 150 Q57 136 70 136 H95 Q111 139 121 154 L121 205 Q137 212 135 227 Q132 239 118 240 H69 Q50 238 40 226 L34 177 Q34 162 45 150Z" fill="{WHITE}" stroke-width="3.5"/>
 <path d="M43 148 Q57 139 66 137 Q77 158 91 160 Q104 156 110 140 L120 150 Q111 172 91 177 Q64 171 43 161Z" fill="#D9D8D2" stroke-width="2.5"/>
 <path d="M108 145 Q117 145 121 154 L120 207 Q134 212 135 227 Q130 237 119 237 H72 Q58 233 55 225 Q91 228 108 220 L108 191 Q106 172 103 163Z" fill="#D9D8D2" stroke-width="2.4"/>
 <path d="M48 158 Q35 168 42 184 Q47 194 69 202 M117 158 Q129 170 122 184 Q117 194 95 202" fill="none" stroke-width="9"/><path d="M48 158 Q35 168 42 184 Q47 194 69 202 M117 158 Q129 170 122 184 Q117 194 95 202" fill="none" stroke="{WHITE}" stroke-width="5"/>
 <path d="M69 199 Q74 197 81 202 L85 205 Q81 210 76 208 L68 205 M96 199 Q91 197 84 202 L80 205 Q84 210 89 208 L97 205" fill="{WHITE}" stroke-width="2.5"/>
 <path d="M61 239 L59 259 Q56 264 51 267 V271 H77 L78 239 M99 240 L99 259 Q97 264 92 267 V271 H119 L118 239" fill="{WHITE}" stroke-width="3"/>
 <g transform="translate(1 9) rotate(3 78 70)">{head('amena','happy')}</g>
 </g>'''
items=[]
for i,(title,caption,art) in enumerate([('Mitu','Quiet pause · cup contact',mitu_cup()),('Amena','Seated listening · open warmth',amena_seated())]):
 x=55+i*750
 items.append(f'<g transform="translate({x} 120)"><rect width="710" height="520" rx="18" fill="#FFFEFA" stroke="#E2E1D9" stroke-width="2"/><text x="32" y="49" font-family="Georgia,serif" font-size="30" fill="{I}">{title}</text><text x="33" y="78" font-family="sans-serif" font-size="15" fill="#77766F">{caption}</text><path d="M52 458 H657" stroke="#D4D3CB" stroke-width="2"/><ellipse cx="332" cy="458" rx="155" ry="9" fill="#EEEDE7"/><g transform="translate(215 95) scale(1.34)">{art}</g></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="720" viewBox="0 0 1600 720"><rect width="1600" height="720" fill="#F1F0EA"/><text x="57" y="56" font-family="Georgia,serif" font-size="36" fill="{I}">Minimal ink · body acting</text><text x="58" y="88" font-family="sans-serif" font-size="16" fill="#77766F">First poses in the new style · original vector drawings, not traced references</text>{''.join(items)}<text x="56" y="686" font-family="sans-serif" font-size="15" fill="#77766F">Static studies; actions are not audio-timed. Hands, anatomy and chair contact need refinement before rigging.</text></svg>'''
Path('approvals/character_designs/minimal_ink_acting_study.svg').write_text(svg,encoding='utf8')
