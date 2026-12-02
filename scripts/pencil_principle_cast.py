"""Original code-built family concept. Inspired by broad acting/clarity principles only.
Output SVG is static review art; no reference imagery or generated imagery used.
"""
from pathlib import Path
I='#3b302b'; W='#fff9ed'
D={
 'mitu':dict(skin='#c58d71',hair='#332d2d',shirt='#67948b',accent='#b55e4c',bottom='#dcd1b3',name='MITU',sub='Young adult · thoughtful',face='M56 58 Q57 28 91 24 Q127 23 132 55 L130 82 Q127 105 108 113 Q89 120 70 108 Q57 98 56 78 Z'),
 'amena':dict(skin='#b77e62',hair='#554e4a',shirt='#6f957d',accent='#dfcfad',bottom='#6f957d',name='AMENA',sub='Mother · grounded',face='M48 59 Q48 26 90 24 Q135 26 139 59 L136 83 Q132 106 109 113 Q87 120 65 108 Q49 98 48 79 Z'),
 'anwar':dict(skin='#b77b5d',hair='#302c2b',shirt='#c8aa85',accent='#e0c69d',bottom='#657a6b',name='ANWAR',sub='Father · memories',face='M49 57 Q51 25 91 24 Q132 24 138 56 L136 83 Q133 107 109 114 Q88 119 64 108 Q50 98 49 79 Z'),
 'karim':dict(skin='#bf8b6d',hair='#817d77',shirt='#d8cbb0',accent='#c1b298',bottom='#708078',name='KARIM',sub='Shopkeeper · later companion',face='M52 59 Q53 29 91 26 Q128 25 136 59 L133 82 Q130 104 109 111 Q89 117 66 106 Q53 96 52 79 Z')}

def head(name, mood='neutral'):
 d=D[name]; skin=d['skin']; hair=d['hair']; older=name in ('amena','karim')
 back=(f'<ellipse cx="128" cy="69" rx="20" ry="24" fill="{hair}" stroke="{I}" stroke-width="3"/>' if name in ('mitu','amena') else '')
 base=f'''{back}<path d="M46 61 Q42 22 76 14 Q112 4 132 26 Q142 38 139 65 L134 81 L51 84Z" fill="{hair}" stroke="{I}" stroke-width="3"/><path d="M51 68 Q40 63 41 76 Q42 85 51 86 M135 67 Q146 63 146 76 Q145 85 136 86" fill="{skin}" stroke="{I}" stroke-width="2.5"/><path d="{d['face']}" fill="{skin}" stroke="{I}" stroke-width="3"/>'''
 if name=='mitu':
  hairtop=f'<path d="M54 60 Q49 34 69 22 Q90 7 112 21 Q132 29 132 50 Q114 48 102 36 Q86 51 54 60Z" fill="{hair}" stroke="{I}" stroke-width="3"/>'
 elif name=='amena':
  hairtop=f'<path d="M48 60 Q45 33 67 21 Q79 14 91 20 Q101 14 115 20 Q135 29 138 54 Q113 50 92 35 Q73 51 48 60Z" fill="{hair}" stroke="{I}" stroke-width="3"/><path d="M60 40 Q71 27 82 28 M105 27 Q120 28 129 40" fill="none" stroke="#a69b91" stroke-width="1.5"/>'
 else:
  hairtop=f'<path d="M50 59 Q43 33 66 20 Q85 10 109 19 Q131 22 137 53 Q119 48 107 37 Q83 49 50 59Z" fill="{hair}" stroke="{I}" stroke-width="3"/>'
 if mood=='concern': brow='M60 53 Q69 43 81 49 M103 49 Q115 43 126 53';mouth='M81 96 Q93 88 104 96'; eyes_y=68
 elif mood=='warm': brow='M62 53 Q72 49 81 54 M103 54 Q114 49 124 53'; mouth='M78 91 Q91 102 107 90';eyes_y=68
 elif mood=='sad': brow='M61 56 Q70 45 81 50 M103 50 Q115 45 125 56';mouth='M80 98 Q92 90 105 98';eyes_y=71
 else: brow='M62 53 Q72 49 81 53 M103 53 Q114 49 124 53';mouth='M80 93 Q93 96 105 92';eyes_y=68
 eyes=f'<path d="M60 {eyes_y} Q70 {eyes_y-9} 81 {eyes_y} Q71 {eyes_y+8} 60 {eyes_y}Z M103 {eyes_y} Q114 {eyes_y-9} 125 {eyes_y} Q115 {eyes_y+8} 103 {eyes_y}Z" fill="{W}" stroke="{I}" stroke-width="2"/><ellipse cx="72" cy="{eyes_y}" rx="3.8" ry="5.5" fill="{I}"/><ellipse cx="114" cy="{eyes_y}" rx="3.8" ry="5.5" fill="{I}"/>'
 extra=''
 if mood=='sad': extra+=f'<path d="M60 66 Q71 72 81 67 M103 67 Q114 72 125 66" fill="none" stroke="{I}" stroke-width="2"/>'
 if name=='anwar': extra+=f'<path d="M76 88 Q84 82 92 87 Q100 82 108 88 Q100 91 92 89 Q84 91 76 88Z" fill="{I}"/>'
 if name=='karim': extra+=f'<g fill="none" stroke="{I}" stroke-width="2.5"><rect x="56" y="60" width="30" height="18" rx="6"/><rect x="99" y="60" width="30" height="18" rx="6"/><path d="M86 67 Q92 64 99 67"/></g>'
 if older: extra+=f'<path d="M58 86 Q64 89 70 88 M116 88 Q123 89 128 86" stroke="#9c6c58" fill="none" stroke-width="1.3"/>'
 return f'<g stroke-linecap="round" stroke-linejoin="round">{base}{hairtop}<path d="{brow}" fill="none" stroke="{I}" stroke-width="3.5"/>{eyes}<path d="M92 69 Q88 80 93 82 L97 81 M{mouth[1:]}" fill="none" stroke="{I}" stroke-width="2.1"/>{extra}</g>'

def figure(name):
 d=D[name];s=d['skin'];t=d['shirt'];a=d['accent'];bot=d['bottom']; wide=name in ('amena','anwar','karim')
 # Separate, simple limbs and contact feet. Display geometry is deliberately not a production rig.
 legs=f'<path d="M67 276 L70 361 L91 361 L99 299 L109 361 L130 361 L133 276Z" fill="{bot}" stroke="{I}" stroke-width="3"/><path d="M70 360 L69 374 Q64 378 60 380 Q58 385 69 386 L91 385 L91 360 M109 360 L110 374 Q105 378 101 381 Q100 386 111 387 L132 385 L130 360" fill="{s}" stroke="{I}" stroke-width="3"/><path d="M60 381 Q74 383 91 380 L92 387 H59 Z M101 382 Q116 384 132 380 L134 387 H100Z" fill="#615146" stroke="{I}" stroke-width="2"/>'
 if name=='amena':
  body=f'<path d="M62 136 Q74 126 85 124 L105 124 Q124 127 138 141 L143 220 Q154 278 149 346 Q97 355 43 346 Q42 281 53 220 L51 157 Q52 143 62 136Z" fill="{t}" stroke="{I}" stroke-width="3.3"/><path d="M67 130 Q77 126 84 125 Q94 145 108 149 Q117 141 123 130 L136 138 Q126 155 109 164 Q83 156 67 140Z" fill="{a}" stroke="{I}" stroke-width="2"/><path d="M127 135 Q141 141 136 159 L75 260 L53 258 L119 143Z" fill="{a}" stroke="{I}" stroke-width="2"/><path d="M119 134 Q126 131 133 139 Q129 169 137 221 L144 332 Q99 344 54 337" fill="none" stroke="{a}" stroke-width="6"/><path d="M72 217 Q77 273 75 322 M90 218 Q96 273 94 326 M109 216 Q115 271 113 326" fill="none" stroke="#587c67" stroke-width="1.6"/>'
 else:
  torso_width='M57 140 Q71 128 84 125 L106 125 Q125 128 138 141 L140 216 Q147 249 140 282 Q97 292 52 282 Q47 250 53 216 L51 158 Q51 147 57 140Z' if wide else 'M64 140 Q76 130 85 126 L104 126 Q121 129 132 141 L133 216 Q140 247 136 280 Q99 288 59 280 Q55 248 60 216 L58 158 Q59 147 64 140Z'
  body=f'<path d="{torso_width}" fill="{t}" stroke="{I}" stroke-width="3.3"/>'
  if name=='mitu': body+=f'<path d="M72 132 Q82 127 86 125 Q93 145 103 149 Q114 142 119 128 L129 137 Q119 156 104 163 Q81 155 72 140Z" fill="{a}" stroke="{I}" stroke-width="2"/><path d="M119 130 Q127 130 131 140 L132 215 L137 266 L125 268 L121 213 Q124 172 115 149Z" fill="{a}" stroke="{I}" stroke-width="2"/>'
  else: body+=f'<path d="M82 127 L98 145 L113 127 M98 145 V209" fill="none" stroke="{I}" stroke-width="2"/><circle cx="102" cy="164" r="2" fill="{I}"/><circle cx="102" cy="182" r="2" fill="{I}"/>'
 # The palms are deliberately simplified but spatially attached; a small asymmetry reads as a gesture.
 arms=f'<path d="M59 144 Q49 146 45 157 L35 207 Q33 218 39 220 Q46 222 49 213 L61 178 M135 145 Q145 148 150 158 L159 193 Q161 200 156 203 Q151 206 147 199 L134 177" fill="{s}" stroke="{I}" stroke-width="3.2"/><path d="M59 141 Q49 143 46 154 L42 168 L58 173 L65 157 M134 141 Q144 144 149 154 L153 168 L139 173 L130 157" fill="{t}" stroke="{I}" stroke-width="3"/><path d="M35 211 Q30 214 31 219 L30 228 Q31 231 33 228 L35 222 L35 231 Q37 233 39 229 L41 222 L41 229 Q43 231 45 227 L47 217 M149 199 Q153 195 158 198 L164 204 Q165 208 162 209 L159 205 L161 212 Q160 215 157 212 L154 207 L155 213 Q153 215 151 212 L147 204" fill="{s}" stroke="{I}" stroke-width="2"/>'
 if name in ('amena','karim'):
  arms=f'<path d="M59 144 Q49 146 45 157 L35 207 Q33 218 39 220 Q46 222 49 213 L61 178" fill="{s}" stroke="{I}" stroke-width="3.2"/><path d="M59 141 Q49 143 46 154 L42 168 L58 173 L65 157" fill="{t}" stroke="{I}" stroke-width="3"/><path d="M35 211 Q30 214 31 219 L30 228 Q31 231 33 228 L35 222 L35 231 Q37 233 39 229 L41 222 L41 229 Q43 231 45 227 L47 217" fill="{s}" stroke="{I}" stroke-width="2"/><path d="M134 141 Q145 144 149 154 L153 168 L139 173 L130 157" fill="{t}" stroke="{I}" stroke-width="3"/><path d="M143 161 Q152 160 157 166 L176 176 Q182 178 179 184 Q176 187 170 184 L151 178Z" fill="{s}" stroke="{I}" stroke-width="3"/><path d="M176 176 Q179 169 182 167 Q184 165 185 168 L182 175 L188 169 Q190 168 191 170 L187 176 L193 173 Q196 173 195 176 L189 181 L193 180 Q195 181 193 184 L185 187 Q181 187 177 184Z" fill="{s}" stroke="{I}" stroke-width="2"/>'
 neck=f'<path d="M82 107 L81 127 Q88 137 98 137 Q108 136 114 127 L111 106Z" fill="{s}" stroke="{I}" stroke-width="3"/>'
 return f'<g stroke-linecap="round" stroke-linejoin="round">{legs}{body}{arms}{neck}<g transform="translate(5 12)">{head(name)}</g></g>'

cards=[]
for index,n in enumerate(D):
 x=40+index*385;d=D[n]; faces=[]
 for j,mood in enumerate(('neutral','concern','sad','warm')):
  xx=23+j*84
  faces.append(f'<g transform="translate({xx} 490)"><rect width="78" height="98" rx="9" fill="#f1e8da"/><g transform="translate(0 3) scale(.41)">{head(n,mood)}</g><text x="39" y="90" text-anchor="middle" font-family="Arial,sans-serif" font-size="9" fill="#707a70">{mood}</text></g>')
 cards.append(f'<g transform="translate({x} 132)"><rect width="360" height="625" rx="17" fill="#fffbf4" stroke="#ded2c0"/><text x="22" y="38" font-family="Arial,sans-serif" font-weight="bold" font-size="22" fill="{I}">{d["name"]}</text><text x="22" y="61" font-family="Arial,sans-serif" font-size="13" fill="#758177">{d["sub"]}</text><ellipse cx="177" cy="468" rx="88" ry="8" fill="#e7dbca"/><g transform="translate(69 68) scale(1.02)">{figure(n)}</g><text x="22" y="484" font-family="Arial,sans-serif" font-size="11" fill="#77877b">EXPRESSION EXPLORATION</text>{"".join(faces)}<text x="22" y="611" font-family="Arial,sans-serif" font-size="11" fill="#899389">SVG vector · review draft</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="820" viewBox="0 0 1600 820"><rect width="1600" height="820" fill="#eee7da"/><text x="42" y="58" font-family="Georgia,serif" font-size="38" fill="{I}">Family cast · expressive line study</text><text x="44" y="91" font-family="Arial,sans-serif" font-size="15" fill="#6e8075">ORIGINAL CODE-BUILT SVG  /  BROAD EXPRESSION PRINCIPLES  /  NOT APPROVED</text>{''.join(cards)}<text x="42" y="793" font-family="Arial,sans-serif" font-size="14" fill="#728276">Static concept only. Additional views, acting poses and audio-timed dialogue remain to be made.</text></svg>'''
p=Path('approvals/character_designs/pencil_principle_family.svg');p.write_text(svg,encoding='utf8'); print(p)
