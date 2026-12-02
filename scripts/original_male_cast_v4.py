"""Original male cast comparisons; draft only, no timed animation."""
from pathlib import Path
from original_cast_v4 import INK,WHITE

def man(who,mood='neutral'):
  a=who=='anwar';skin='#B47C5D' if a else '#BA8A70';hair='#343331' if a else '#777771';top='#C5A784' if a else '#DCCDB3';lower='#667E73' if a else '#677879'
  face=f'M67 83 Q68 32 131 31 Q196 33 200 83 L199 116 Q196 151 170 165 Q134 179 100 164 Q68 148 67 116Z' if a else 'M70 87 Q71 39 130 39 Q190 40 196 86 L195 117 Q192 147 167 160 Q133 174 102 160 Q72 146 71 118Z'
  hairpath='M66 91 Q58 46 84 25 Q112 4 151 14 Q191 18 199 54 L199 81 Q173 68 151 52 Q118 66 66 91Z' if a else 'M69 90 Q64 49 85 31 Q108 14 130 22 Q147 16 170 30 Q192 44 196 83 Q178 72 159 62 Q143 56 127 58 Q96 66 69 90Z'
  glasses='' if a else f'<g fill="none" stroke="{INK}" stroke-width="3"><rect x="79" y="95" width="38" height="26" rx="9"/><rect x="145" y="95" width="38" height="26" rx="9"/><path d="M117 106 Q130 100 145 106"/></g>'
  moustache=f'<path d="M109 138 Q120 130 132 137 Q144 130 156 138 Q145 143 133 140 Q120 143 109 138Z" fill="{INK}"/>' if a else ''
  age='' if a else '<path d="M83 125 q8 3 14 1 M165 125 q8 2 15 -1 M106 78 q24 -4 48 0" fill="none" stroke="#9F755F" stroke-width="1.5"/>'
  brows=('<path d="M82 86 Q94 79 106 85 M155 85 Q167 79 180 86"/>' if mood!='worried' else '<path d="M82 86 Q94 77 106 82 M155 82 Q167 77 180 86"/>')
  mouth=('<path d="M116 147 Q133 154 151 146"/>' if mood!='worried' else '<path d="M116 150 Q133 144 151 150"/>')
  head=f'''<path d="M63 93 Q56 40 89 21 Q118 3 154 14 Q194 20 203 62 L201 128 Q193 139 174 140 L92 140 Q68 138 63 128Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>
  <path d="M68 98 Q55 93 55 107 Q55 120 68 122 M198 98 Q211 93 211 107 Q210 120 198 122" fill="{skin}" stroke="{INK}" stroke-width="2.6"/>
  <path d="{face}" fill="{skin}" stroke="{INK}" stroke-width="3"/><path d="{hairpath}" fill="{hair}" stroke="{INK}" stroke-width="3"/>
  <g fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round">{brows}{mouth}</g>
  <ellipse cx="94" cy="105" rx="8.5" ry="10.5" fill="{WHITE}" stroke="{INK}" stroke-width="2"/><ellipse cx="168" cy="105" rx="8.5" ry="10.5" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>
  <ellipse cx="95" cy="106" rx="4.5" ry="6.5" fill="{INK}"/><ellipse cx="168" cy="106" rx="4.5" ry="6.5" fill="{INK}"/><path d="M131 105 Q126 120 133 123 L139 122" fill="none" stroke="#956B55" stroke-width="2.4"/>{age}{moustache}{glasses}'''
  # Broader body for Anwar; rounded and slightly softer for Karim, neither identical.
  body=f'''<g stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">
  <path d="M83 353 L86 464 Q97 468 111 465 L129 390 L148 465 Q160 469 176 464 L178 353Z" fill="{lower}" stroke-width="3.2"/>
  <path d="M87 464 L85 487 Q82 495 72 498 L72 504 H112 L112 465 M148 465 L149 489 Q146 496 138 499 L138 504 H177 L176 465" fill="{skin}" stroke-width="3"/>
  <path d="M72 499 Q92 501 112 498 L113 506 H71Z M138 500 Q158 502 177 499 L179 506 H137Z" fill="#5E5148" stroke-width="2"/>
  <path d="M81 202 Q64 205 59 223 L47 289 Q47 299 54 301 Q61 302 64 292 L80 249 M180 201 Q196 205 202 223 L215 280 Q217 290 210 292 Q203 293 200 284 L179 249" fill="{skin}" stroke-width="3.2"/>
  <path d="M79 197 Q92 185 111 183 L155 183 Q177 187 186 201 Q195 252 192 292 Q202 330 192 366 Q135 379 70 366 Q62 328 71 292 Q68 252 79 197Z" fill="{top}" stroke-width="3.2"/>
  <path d="M80 198 Q65 202 61 219 L56 237 L75 244 L87 221 M179 197 Q195 203 200 219 L206 239 L188 246 L175 220" fill="{top}" stroke-width="3.2"/>
  <path d="M111 158 L110 189 Q131 205 154 188 L153 158Z" fill="{skin}" stroke-width="3"/>
  <path d="M109 185 L130 205 L155 185 M131 206 V283" fill="none" stroke="{INK}" stroke-width="2.4"/>
  <circle cx="135" cy="227" r="2" fill="{INK}"/><circle cx="135" cy="245" r="2" fill="{INK}"/>
  <path d="M47 290 Q42 293 42 300 L41 309 Q42 312 45 310 L47 304 L47 313 Q49 316 51 313 L53 305 L53 313 Q55 315 57 312 L59 303 L59 309 Q61 311 63 308 L64 299 Q64 295 60 293Z M205 284 Q209 282 213 285 L218 293 Q220 296 217 298 L213 293 L215 300 Q214 303 211 300 L208 294 L209 301 Q208 304 205 300 L202 293 L201 298 Q199 299 197 296 L196 290 Q196 286 201 284Z" fill="{skin}" stroke-width="2"/><g transform="translate(16 20) scale(.88)">{head}</g></g>'''
  return body
cards=[]
for idx,(name,description) in enumerate([('anwar','Mitu’s father · memories only'),('karim','Stationery shopkeeper · later companion')]):
 x=55+idx*745
 cards.append(f'<g transform="translate({x} 130)"><rect width="710" height="650" rx="20" fill="#FFF9EF"/><text x="30" y="48" font-family="Georgia,serif" font-size="32" fill="{INK}">{name.title()}</text><text x="30" y="77" font-family="sans-serif" font-size="15" fill="#62776D">{description}</text><path d="M42 618 H294" stroke="#DACDB9" stroke-width="2"/><ellipse cx="169" cy="618" rx="95" ry="9" fill="#E7DDC9"/><g transform="translate(40 112)">{man(name)}</g><svg x="326" y="130" width="290" height="286" viewBox="0 0 250 190">{man(name,'worried')}</svg><rect x="320" y="440" width="353" height="126" rx="12" fill="#F4EADD"/><text x="343" y="475" font-family="sans-serif" font-size="15" fill="#62776D">Visual differences under exploration:</text><text x="343" y="503" font-family="sans-serif" font-size="14" fill="#62776D">{('solid frame, moustache, shop shirt' if name=='anwar' else 'grey hair, glasses, lighter cotton')}</text><text x="343" y="529" font-family="sans-serif" font-size="14" fill="#62776D">Static pose · no timing implied</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="870" viewBox="0 0 1600 870"><rect width="1600" height="870" fill="#EDE5D5"/><text x="56" y="60" font-family="Georgia,serif" font-size="38" fill="{INK}">Anwar &amp; Karim · original cast study</text><text x="58" y="94" font-family="sans-serif" font-size="16" fill="#62776D">Two distinct adults · early coloured vector exploration · not approved</text>{''.join(cards)}<text x="56" y="837" font-family="sans-serif" font-size="15" fill="#62776D">Turnarounds, gestures, age distinction and story-specific acting still need further work.</text></svg>'''
Path('approvals/character_designs/original_male_cast_v4.svg').write_text(svg,encoding='utf8')
