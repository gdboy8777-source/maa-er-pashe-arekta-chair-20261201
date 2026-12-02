"""Original character exploration, informed by broad cartoon-animation principles.
Static exploratory SVG only. No source character, pose, asset, or scene is traced.
"""
from pathlib import Path
INK='#383735'; CREAM='#FFF8EC'; WHITE='#FFFDF6'

def head(who,mood='neutral'):
    if who=='mitu':
      skin='#C88D70'; hair='#302C31'; shadow='#A36D58'
      # A narrow oval, a side-swept part, and low knot distinguish her from the mother.
      silhouette=f'<path d="M64 97 Q57 42 89 23 Q112 7 146 13 Q179 16 194 40 Q206 58 202 105 L198 131 Q180 142 135 145 Q85 142 67 129Z" fill="{hair}" stroke="{INK}" stroke-width="3"/><path d="M190 116 Q211 111 213 131 Q214 148 198 153Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
      face=f'<path d="M73 88 Q74 39 132 36 Q185 37 193 81 L194 119 Q191 152 168 166 Q137 184 105 165 Q76 149 74 117Z" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
      hairstroke=f'<path d="M72 90 Q67 45 95 25 Q117 12 145 17 Q181 17 192 49 Q196 64 194 80 Q174 77 158 56 Q130 77 72 90Z" fill="{hair}" stroke="{INK}" stroke-width="3"/><path d="M91 47 Q111 28 136 29" fill="none" stroke="#61514A" stroke-width="2"/>'
      ears=f'<path d="M74 99 Q62 94 61 107 Q62 121 75 121 M193 99 Q205 96 205 108 Q204 120 193 121" fill="{skin}" stroke="{INK}" stroke-width="2.6"/>'
      age=''; earrings=f'<circle cx="71" cy="123" r="3.3" fill="#D9AD59" stroke-width="1.5"/><circle cx="198" cy="123" r="3.3" fill="#D9AD59" stroke-width="1.5"/>'
      left,right=104,159; eye_y=103
    else:
      skin='#B98164';hair='#55514D';shadow='#966955'
      # Wider roundish jaw, low centre-parted hair and small grey streaks.
      silhouette=f'<path d="M52 101 Q45 48 78 25 Q105 7 143 14 Q178 16 198 42 Q210 63 205 106 L202 128 Q189 140 139 143 Q85 141 57 128Z" fill="{hair}" stroke="{INK}" stroke-width="3"/><path d="M196 112 Q216 112 216 131 Q215 147 200 153Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
      face=f'<path d="M62 87 Q65 38 130 37 Q194 40 199 87 L199 118 Q197 151 170 165 Q139 181 104 165 Q66 148 63 116Z" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
      hairstroke=f'<path d="M62 91 Q56 48 83 27 Q104 13 130 18 L136 32 Q150 14 169 23 Q194 31 199 59 L199 81 Q165 75 137 53 Q113 77 62 91Z" fill="{hair}" stroke="{INK}" stroke-width="3"/><path d="M80 55 Q96 35 117 33 M152 34 Q171 35 182 50" fill="none" stroke="#99958A" stroke-width="2.3"/>'
      ears=f'<path d="M62 97 Q50 92 49 105 Q50 119 63 121 M199 97 Q212 92 212 105 Q211 118 199 120" fill="{skin}" stroke="{INK}" stroke-width="2.6"/>'
      age=f'<path d="M79 125 q9 4 16 1 M164 125 q10 3 17 -1 M105 72 q25 -3 47 0" fill="none" stroke="{shadow}" stroke-width="1.3"/>'
      earrings=f'<circle cx="58" cy="122" r="3.3" fill="#D9AD59" stroke-width="1.5"/><circle cx="205" cy="122" r="3.3" fill="#D9AD59" stroke-width="1.5"/>'
      left,right=98,163;eye_y=101
    if mood=='worried':
        brow=f'<path d="M{left-13} {eye_y-20} Q{left-5} {eye_y-26} {left+9} {eye_y-22} M{right-9} {eye_y-22} Q{right+5} {eye_y-26} {right+13} {eye_y-20}"/>'
        mouth='<path d="M118 145 Q132 138 147 145"/>'
        pupiloffset=1
    elif mood=='smile':
        brow=f'<path d="M{left-13} {eye_y-20} Q{left} {eye_y-25} {left+10} {eye_y-20} M{right-10} {eye_y-20} Q{right} {eye_y-25} {right+13} {eye_y-20}"/>'
        mouth='<path d="M116 141 Q132 153 149 140"/>'
        pupiloffset=-1
    elif mood=='sad':
        brow=f'<path d="M{left-12} {eye_y-20} Q{left-4} {eye_y-25} {left+9} {eye_y-20} M{right-9} {eye_y-20} Q{right+4} {eye_y-25} {right+12} {eye_y-20}"/>'
        mouth='<path d="M120 146 Q132 140 145 145"/>';pupiloffset=2
    else:
        brow=f'<path d="M{left-13} {eye_y-20} Q{left} {eye_y-25} {left+10} {eye_y-20} M{right-10} {eye_y-20} Q{right} {eye_y-25} {right+13} {eye_y-20}"/>'
        mouth='<path d="M119 143 Q132 148 146 141"/>';pupiloffset=0
    eyes=f'''<ellipse cx="{left}" cy="{eye_y}" rx="11.5" ry="14" fill="{WHITE}" stroke="{INK}" stroke-width="2.2"/><ellipse cx="{right}" cy="{eye_y}" rx="11.5" ry="14" fill="{WHITE}" stroke="{INK}" stroke-width="2.2"/>
    <ellipse cx="{left+pupiloffset}" cy="{eye_y+1}" rx="5" ry="7.5" fill="{INK}"/><ellipse cx="{right+pupiloffset}" cy="{eye_y+1}" rx="5" ry="7.5" fill="{INK}"/><circle cx="{left+pupiloffset+1}" cy="{eye_y-2}" r="1.6" fill="white"/><circle cx="{right+pupiloffset+1}" cy="{eye_y-2}" r="1.6" fill="white"/>'''
    if mood=='sad':
        eyes+=f'<path d="M{left-11} {eye_y-3} Q{left} {eye_y-1} {left+11} {eye_y-3} M{right-11} {eye_y-3} Q{right} {eye_y-1} {right+11} {eye_y-3}" fill="none" stroke="{INK}" stroke-width="2"/>'
    features=f'<g fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round">{brow}{mouth}</g>{eyes}<path d="M132 {eye_y+3} Q127 {eye_y+18} 133 {eye_y+20} L139 {eye_y+19}" fill="none" stroke="{shadow}" stroke-width="2.5"/>'
    return f'<g stroke-linecap="round" stroke-linejoin="round">{silhouette}{ears}{face}{hairstroke}{features}{age}{earrings}</g>'

def figure(who):
  if who=='mitu':
    skin='#C88D70'; top='#699890';bottom='#DED3B8'; scarf='#B95F49'
    legs=f'<path d="M78 362 L80 469 Q91 474 105 470 L125 393 L143 470 Q157 474 172 469 L173 362Z" fill="{bottom}" stroke="{INK}" stroke-width="3.2"/><path d="M83 469 L82 492 Q80 499 72 501 Q70 506 83 508 L106 507 L105 470 M143 470 L144 493 Q142 499 135 501 Q133 507 145 509 L172 507 L171 469" fill="{skin}" stroke="{INK}" stroke-width="3"/><path d="M70 501 Q88 503 106 501 L107 509 L69 510Z M134 502 Q152 504 172 501 L175 510 L133 510Z" fill="#5D5048" stroke="{INK}" stroke-width="2"/>'
    torso=f'<path d="M84 196 Q99 185 112 183 L152 183 Q173 185 185 200 L190 277 Q200 319 192 373 Q136 387 64 372 Q59 330 69 278 L69 222 Q70 204 84 196Z" fill="{top}" stroke="{INK}" stroke-width="3.2"/><path d="M84 193 Q96 187 105 184 Q116 208 134 216 Q150 207 158 184 L174 193 Q165 220 134 232 Q105 221 84 206Z" fill="{scarf}" stroke="{INK}" stroke-width="2.2"/><path d="M160 189 Q172 187 179 196 Q173 232 182 277 L189 350 Q178 354 166 351 L164 286 Q168 239 154 210Z" fill="#A95243" stroke="{INK}" stroke-width="2"/>'
  else:
    skin='#B98164';top='#779983';scarf='#D8C7A4'
    legs=f'<path d="M83 442 L82 483 Q81 493 72 497 Q70 503 84 505 L107 504 L108 442 M145 442 L146 484 Q145 493 137 498 Q135 504 148 506 L174 504 L173 442" fill="{skin}" stroke="{INK}" stroke-width="3"/><path d="M70 498 Q89 501 108 497 L108 506 L69 507Z M136 500 Q154 502 174 498 L177 506 L135 508Z" fill="#65564B" stroke="{INK}" stroke-width="2"/>'
    torso=f'<path d="M81 195 Q99 183 111 182 L152 182 Q176 184 188 202 L194 289 Q208 355 201 451 Q139 467 58 450 Q54 367 65 291 L65 220 Q66 204 81 195Z" fill="{top}" stroke="{INK}" stroke-width="3.2"/><path d="M82 192 Q96 186 104 184 Q115 207 135 217 Q152 207 159 184 L176 195 Q166 221 135 233 Q103 223 82 207Z" fill="{scarf}" stroke="{INK}" stroke-width="2.2"/><path d="M160 189 Q172 188 180 198 Q174 234 187 283 L193 437 Q140 450 76 439 L76 431 Q133 438 174 426 L171 285 Q166 243 154 210Z" fill="#628B77" stroke="{INK}" stroke-width="2"/><path d="M165 194 Q174 193 178 200 Q172 238 185 284 L190 434 Q140 447 76 436" fill="none" stroke="{scarf}" stroke-width="5"/><path d="M99 270 Q107 343 104 414 M121 275 Q129 351 125 420 M144 273 Q150 349 146 419" fill="none" stroke="#729D88" stroke-width="2"/>'
  arms=f'''<path d="M77 205 Q61 208 55 228 L44 292 Q43 302 50 305 Q57 306 61 296 L77 251 M180 205 Q195 209 201 226 L215 267 Q220 279 212 284 Q205 288 199 277 L181 252" fill="{skin}" stroke="{INK}" stroke-width="3.2"/><path d="M75 201 Q62 202 57 216 L52 236 L71 243 L84 220 M178 199 Q191 203 197 216 L205 238 L188 247 L176 224" fill="{top}" stroke="{INK}" stroke-width="3.2"/>
  <path d="M44 296 Q40 300 39 306 L38 315 Q38 319 41 319 L43 312 L42 321 Q43 324 46 322 L48 313 L48 321 Q49 324 52 321 L54 312 L54 318 Q56 320 58 317 L60 307 Q60 302 56 299Z M207 278 Q211 275 215 278 L220 285 Q222 289 219 290 L215 286 L217 293 Q216 296 213 293 L210 288 L211 295 Q209 297 207 293 L204 286 L203 291 Q201 292 199 289 L198 283 Q198 279 202 278Z" fill="{skin}" stroke="{INK}" stroke-width="2.2"/>'''
  neck=f'<path d="M111 159 L109 189 Q120 200 134 201 Q148 200 158 190 L156 157Z" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
  return f'<g stroke-linecap="round" stroke-linejoin="round">{legs}{arms}{torso}{neck}{head(who,"neutral")}</g>'

blocks=[]
for idx,(who,headline) in enumerate([('mitu','Thoughtful · younger adult'),('amena','Gentle · grounded elder')]):
 x=44+idx*755
 expressions=[]
 for i,(m,label) in enumerate([('neutral','neutral'),('worried','concern'),('sad','grief'),('smile','warmth')]):
  xx=310+(i%2)*185; yy=120+(i//2)*194
  expressions.append(f'<g transform="translate({xx} {yy})"><rect width="175" height="178" rx="12" fill="#F5EEE1"/><g transform="translate(9 0) scale(.59)">{head(who,m)}</g><text x="87" y="162" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#66786D">{label}</text></g>')
 blocks.append(f'<g transform="translate({x} 130)"><rect width="712" height="690" rx="22" fill="#FFFAF0"/><text x="30" y="49" font-family="Georgia,serif" font-size="32" fill="{INK}">{who.title()}</text><text x="30" y="78" font-family="sans-serif" font-size="15" fill="#647A70">{headline}</text><path d="M31 612 H290" stroke="#D7C8B3" stroke-width="2"/><ellipse cx="160" cy="612" rx="99" ry="9" fill="#E8DECB"/><g transform="translate(37 100)">{figure(who)}</g><text x="310" y="84" font-family="sans-serif" font-size="13" letter-spacing="1.5" fill="#647A70">FACE / ACTING RANGE</text>{"".join(expressions)}<text x="30" y="660" font-family="sans-serif" font-size="13" fill="#647A70">Early study · clothing and proportions remain adjustable</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="910" viewBox="0 0 1600 910"><rect width="1600" height="910" fill="#EDE5D5"/><text x="48" y="61" font-family="Georgia,serif" font-size="39" fill="{INK}">A new Bengali family cartoon · character studies</text><text x="50" y="97" font-family="sans-serif" font-size="17" fill="#647A70">ORIGINAL VECTOR ART · INSPIRED BY BROAD CHARACTER READABILITY · UNAPPROVED</text>{''.join(blocks)}<text x="48" y="880" font-family="sans-serif" font-size="15" fill="#647A70">Static character exploration—not finished rigs, measured lip-sync, environment or animation.</text></svg>'''
Path('approvals/character_designs/original_family_cast_v4.svg').write_text(svg,encoding='utf8')
