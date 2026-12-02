"""Original coloured vector portrait exploration informed by broad research, not reference tracing."""
from pathlib import Path
INK='#433B38'
mitu=f'''<g stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">
<!-- back hair and bun -->
<path d="M92 164 Q76 98 107 58 Q142 20 199 34 Q252 43 258 104 L249 220 Q232 246 179 244 Q123 243 99 219Z" fill="#322D30" stroke-width="4"/><ellipse cx="247" cy="170" rx="25" ry="34" fill="#322D30" stroke-width="4"/>
<!-- shoulders and clothes -->
<path d="M92 328 Q108 293 146 282 L155 259 L202 259 L213 282 Q255 289 273 327 L292 430 H74Z" fill="#4F9790" stroke-width="4"/>
<path d="M130 286 Q143 280 152 278 Q163 308 182 315 Q202 305 209 279 L226 286 Q214 329 183 338 Q151 329 130 302Z" fill="#D16D55" stroke-width="3"/>
<path d="M215 286 Q226 286 234 292 Q226 328 237 383 L246 430 H216 L211 381 Q216 335 203 312Z" fill="#C35D49" stroke-width="2.5"/>
<path d="M148 238 L148 284 Q164 300 186 300 Q201 298 210 283 L208 238Z" fill="#BD8265" stroke-width="4"/>
<!-- ears and face -->
<path d="M109 153 Q91 146 91 163 Q90 183 109 188 M239 153 Q255 147 256 164 Q254 184 239 188" fill="#C88F6D" stroke-width="3.5"/>
<path d="M108 138 Q107 75 171 72 Q235 73 240 137 L238 183 Q235 225 205 246 Q176 263 146 246 Q113 228 110 185Z" fill="#CE9878" stroke-width="4"/>
<path d="M107 146 Q97 90 120 65 Q142 37 177 40 Q228 36 241 75 Q248 94 240 125 Q223 114 211 94 Q187 110 151 120 Q128 127 107 146Z" fill="#322D30" stroke-width="4"/>
<path d="M121 86 Q142 58 171 58" fill="none" stroke="#65534C" stroke-width="2.5"/>
<!-- eyes, brows, nose -->
<path d="M124 147 Q137 140 151 142 M187 142 Q203 138 216 146" fill="none" stroke-width="3.5"/>
<path d="M124 162 Q135 151 150 158 Q153 169 144 173 Q131 177 124 166Z M187 157 Q199 149 214 158 L215 164 Q210 173 199 171 Q190 171 187 164Z" fill="#FFFAEF" stroke-width="2.4"/>
<ellipse cx="145" cy="163" rx="4.8" ry="7.2" fill="{INK}" stroke="none"/><ellipse cx="208" cy="161" rx="4.8" ry="7.2" fill="{INK}" stroke="none"/><circle cx="146" cy="160" r="1.6" fill="#FFF" stroke="none"/><circle cx="209" cy="158" r="1.6" fill="#FFF" stroke="none"/>
<path d="M173 160 Q168 181 175 186 L182 185" fill="none" stroke="#A36C54" stroke-width="2.8"/><path d="M154 207 Q172 200 191 205" fill="none" stroke-width="3"/>
<circle cx="107" cy="188" r="4" fill="#E6B85C" stroke-width="2"/><circle cx="242" cy="188" r="4" fill="#E6B85C" stroke-width="2"/>
</g>'''
amena=f'''<g stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">
<path d="M87 169 Q74 107 108 65 Q141 24 196 36 Q246 44 258 103 L250 215 Q235 242 180 244 Q120 243 96 216Z" fill="#57524E" stroke-width="4"/><ellipse cx="248" cy="174" rx="25" ry="32" fill="#57524E" stroke-width="4"/>
<path d="M83 330 Q103 291 144 283 L153 259 L203 259 L213 282 Q257 293 278 329 L299 430 H65Z" fill="#7A9B84" stroke-width="4"/>
<path d="M132 287 Q144 281 153 279 Q163 306 184 316 Q205 305 211 280 L229 290 Q217 327 185 339 Q149 327 132 304Z" fill="#E6C495" stroke-width="3"/>
<path d="M219 289 Q230 291 235 297 Q228 332 241 377 L251 430 H209 L208 381 Q211 342 203 313Z" fill="#648B79" stroke-width="2.5"/><path d="M218 308 Q220 349 226 382 L234 430" fill="none" stroke="#E6C495" stroke-width="5"/>
<path d="M148 239 L147 284 Q163 298 183 299 Q201 296 210 284 L208 238Z" fill="#A87258" stroke-width="4"/>
<path d="M106 153 Q90 147 90 164 Q91 181 108 186 M239 153 Q254 146 256 163 Q254 181 240 187" fill="#B98164" stroke-width="3.5"/>
<path d="M106 139 Q109 79 172 76 Q236 78 240 139 L238 183 Q235 227 204 245 Q174 261 143 244 Q110 226 108 183Z" fill="#BF8B6F" stroke-width="4"/>
<path d="M105 147 Q98 99 117 73 Q137 46 169 45 Q176 45 182 48 Q191 41 201 46 Q235 53 240 93 L240 129 Q214 119 183 93 Q154 120 105 137Z" fill="#57524E" stroke-width="4"/>
<path d="M121 87 Q138 66 154 63 M195 60 Q216 63 229 83" fill="none" stroke="#9D9B90" stroke-width="3"/>
<path d="M123 148 Q137 141 151 145 M188 145 Q202 139 216 146" fill="none" stroke-width="3"/>
<path d="M123 162 Q135 153 151 160 L150 167 Q143 173 133 171 Q125 170 123 166Z M187 161 Q201 152 216 161 L215 167 Q209 173 198 171 Q190 171 187 166Z" fill="#FFFAEF" stroke-width="2.4"/>
<ellipse cx="137" cy="163" rx="4.8" ry="6.7" fill="{INK}" stroke="none"/><ellipse cx="200" cy="162" rx="4.8" ry="6.7" fill="{INK}" stroke="none"/>
<path d="M172 162 Q168 180 175 185 L182 184 M153 204 Q172 216 194 202" fill="none" stroke-width="2.8"/>
<path d="M123 178 q8 3 15 1 M205 178 q8 2 14 -1 M148 134 q25 -4 51 0" fill="none" stroke="#996C58" stroke-width="1.8"/>
<circle cx="106" cy="188" r="4" fill="#E6B85C" stroke-width="2"/><circle cx="242" cy="188" r="4" fill="#E6B85C" stroke-width="2"/>
</g>'''
cards=[]
for i,(name,tag,art,bg) in enumerate([('Mitu','worried · thoughtful',mitu,'#D5E8DD'),('Amena','gentle · listening',amena,'#F0DFC5')]):
 x=45+i*760
 cards.append(f'<g transform="translate({x} 125)"><rect width="720" height="650" rx="22" fill="#FFF9ED"/><rect x="24" y="24" width="672" height="500" rx="15" fill="{bg}"/><ellipse cx="362" cy="507" rx="210" ry="25" fill="#8A9D8A" opacity=".15"/><g transform="translate(152 35) scale(1.14)">{art}</g><text x="38" y="580" font-family="Georgia,serif" font-size="34" fill="{INK}">{name}</text><text x="40" y="612" font-family="sans-serif" font-size="16" fill="#65766B">{tag} · original 2D vector exploration</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="880" viewBox="0 0 1600 880"><rect width="1600" height="880" fill="#EFE6D7"/><text x="48" y="58" font-family="Georgia,serif" font-size="38" fill="{INK}">Colour &amp; character · new study</text><text x="50" y="93" font-family="sans-serif" font-size="17" fill="#63786B">Original vector characters · expressive family animation principles · not approved</text>{''.join(cards)}<text x="50" y="839" font-family="sans-serif" font-size="16" fill="#63786B">Early bust studies only. Full views, individual acting, all cast, colours and environment remain in development.</text></svg>'''
Path('approvals/character_designs/colour_tv_character_study.svg').write_text(svg,encoding='utf8')
