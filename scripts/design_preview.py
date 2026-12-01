"""Hand-authored preliminary SVG art exploration. Not approved rigs or final artwork."""
from pathlib import Path
P='#283B42'

def person(kind):
    # Coordinates describe a 260x440 full-body character. All forms are original SVG paths.
    if kind=='mitu':
        skin='#BF8B6C';skinshadow='#A87459';hair='#29363A';top='#678E88';bottom='#D6CCB5';scarf='#B95F49'
        hairback='<path d="M68 96 Q53 45 82 24 Q111 -3 150 19 Q179 31 175 77 L173 117 Q154 136 70 125Z" fill="%s" stroke="%s" stroke-width="5"/><ellipse cx="162" cy="91" rx="23" ry="26" fill="%s" stroke="%s" stroke-width="5"/>'%(hair,P,hair,P)
        clothing=f'''<path d="M73 154 Q86 141 103 139 L142 139 Q165 140 177 157 L191 272 Q163 286 126 286 Q91 285 62 273Z" fill="{top}" stroke="{P}" stroke-width="5"/>
        <path d="M86 150 Q99 145 104 143 Q110 172 131 192 Q153 171 155 143 L170 151 Q159 185 131 213 Q101 189 86 150Z" fill="{scarf}"/>
        <path d="M156 146 Q174 158 174 176 L184 276 Q171 280 155 282 L149 189Z" fill="{scarf}" opacity=".9"/>
        <path d="M81 277 L83 365 Q94 380 118 379 L126 294 L134 379 Q156 383 173 369 L173 278" fill="{bottom}" stroke="{P}" stroke-width="5"/>
        <path d="M91 365 L91 402 Q104 410 118 401 L118 378 M142 378 L142 403 Q154 409 168 401 L168 370" fill="{skin}" stroke="{P}" stroke-width="5"/>
        <path d="M88 400 Q98 397 117 401 L119 412 Q106 417 82 414 Q78 411 88 400 M140 401 Q155 397 169 400 Q182 407 181 413 Q158 416 139 413Z" fill="{P}"/>
        <path d="M88 239 L88 269 M173 241 L173 269" fill="none" stroke="#456F6B" stroke-width="3"/>'''
        wrinkle=''
    else:
        skin='#B98667';skinshadow='#9D6F59';hair='#59615B';top='#73907B';bottom='#617D70';scarf='#D0C5A3'
        hairback='<path d="M66 98 Q50 47 77 25 Q107 -3 153 18 Q183 33 176 95 L170 122 Q118 138 70 119Z" fill="%s" stroke="%s" stroke-width="5"/><ellipse cx="163" cy="89" rx="23" ry="25" fill="%s" stroke="%s" stroke-width="5"/>'%(hair,P,hair,P)
        clothing=f'''<path d="M76 151 Q93 139 109 138 L146 138 Q169 142 180 162 L187 268 L177 377 Q146 394 91 382 L68 375 L66 260Z" fill="{top}" stroke="{P}" stroke-width="5"/>
        <path d="M80 148 Q92 144 102 141 Q117 173 151 192 Q165 184 175 166 L184 181 Q174 211 152 229 Q110 214 83 185Z" fill="{scarf}" stroke="{P}" stroke-width="3"/>
        <path d="M91 185 Q120 208 153 220 L176 225 L169 368 Q153 381 117 380 L94 374Z" fill="{bottom}"/>
        <path d="M92 372 Q121 385 171 370 L173 380 Q135 395 93 385Z" fill="{scarf}"/>
        <path d="M99 386 L98 402 Q108 410 121 403 L121 390 M143 390 L143 403 Q155 411 168 403 L168 383" fill="{skin}" stroke="{P}" stroke-width="5"/>
        <path d="M94 402 Q108 400 122 402 L123 412 Q109 417 89 414 Q86 410 94 402 M141 403 Q155 400 169 402 Q179 406 179 413 Q160 416 140 414Z" fill="{P}"/>
        <path d="M113 233 Q121 300 119 356 M134 235 Q138 309 134 360 M154 230 Q153 308 150 358" fill="none" stroke="#536F65" stroke-width="3" opacity=".65"/>'''
        wrinkle=f'<path d="M86 83 q8 -4 15 0 M140 83 q8 -4 15 0 M89 101 q7 4 13 3 M140 104 q8 1 14 -4" stroke="{skinshadow}" stroke-width="2" fill="none"/>'
    return f'''<g stroke-linecap="round" stroke-linejoin="round">{hairback}
      <path d="M103 118 L103 146 Q124 158 143 145 L142 115Z" fill="{skin}" stroke="{P}" stroke-width="5"/>
      {clothing}
      <path d="M72 155 Q56 159 51 183 L40 248 Q38 258 47 262 Q55 265 60 252 L78 204" fill="{skin}" stroke="{P}" stroke-width="5"/>
      <path d="M173 155 Q187 160 192 184 L202 249 Q204 261 195 263 Q186 265 181 253 L166 203" fill="{skin}" stroke="{P}" stroke-width="5"/>
      <path d="M45 251 l4 5 M51 250 l4 5 M188 251 l4 5 M194 249 l4 5" fill="none" stroke="{skinshadow}" stroke-width="2.2"/>
      <path d="M67 162 Q70 154 80 152 L88 180 L74 203 L55 195 Q58 172 67 162 M167 151 Q177 153 184 164 L195 197 L177 205 L164 179Z" fill="{top}" stroke="{P}" stroke-width="5"/>
      <path d="M72 64 Q72 27 123 25 Q171 27 171 65 L168 95 Q165 120 143 129 Q122 140 100 128 Q76 119 74 94Z" fill="{skin}" stroke="{P}" stroke-width="5"/>
      <path d="M72 64 Q69 30 93 22 Q125 7 153 25 Q166 32 171 52 Q142 43 121 36 Q99 55 72 64Z" fill="{hair}" stroke="{P}" stroke-width="5"/>
      <path d="M92 67 Q100 61 109 65 M136 65 Q145 61 153 67" fill="none" stroke="{P}" stroke-width="4"/>
      <path d="M93 77 Q101 71 110 78 Q103 83 94 79 M136 78 Q145 71 154 77 Q149 82 139 80" fill="#F1DFCB" stroke="{P}" stroke-width="2.5"/>
      <circle cx="102" cy="77" r="3.7" fill="{P}"/><circle cx="146" cy="77" r="3.7" fill="{P}"/>
      <path d="M123 78 Q120 90 125 94 L130 94" fill="none" stroke="{skinshadow}" stroke-width="3"/>
      <path d="M112 107 Q123 112 136 106" fill="none" stroke="{P}" stroke-width="3.5"/>{wrinkle}
      <circle cx="73" cy="96" r="4" fill="#D5A94F"/><circle cx="171" cy="96" r="4" fill="#D5A94F"/>
    </g>'''

if __name__ == '__main__':
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="1600" height="1000">
    <rect width="1600" height="1000" fill="#EDE1CA"/>
    <path d="M0 0 H1600 V235 Q1070 200 780 230 Q420 270 0 220Z" fill="#D5C5A7" opacity=".35"/>
    <text x="90" y="90" fill="{P}" font-family="Georgia,serif" font-size="47" font-weight="bold">A world that feels lived in</text>
    <text x="94" y="132" fill="#52736C" font-family="Arial,sans-serif" font-size="20" letter-spacing="3">MAA-ER PASHE AREKTA CHAIR / EARLY LOOK DEVELOPMENT</text>
    <rect x="75" y="180" width="690" height="600" rx="26" fill="#F4EADD"/>
    <rect x="835" y="180" width="690" height="600" rx="26" fill="#F4EADD"/>
    <path d="M112 700 Q397 676 727 701 M870 701 Q1172 677 1489 701" stroke="#CABCA4" stroke-width="3" fill="none"/>
    <ellipse cx="374" cy="700" rx="153" ry="16" fill="#D6C9B4" opacity=".6"/><ellipse cx="1131" cy="700" rx="153" ry="16" fill="#D6C9B4" opacity=".6"/>
    <g transform="translate(214 208) scale(1.17)">{person('mitu')}</g>
    <g transform="translate(986 253) scale(1.07)">{person('amena')}</g>
    <text x="504" y="349" fill="{P}" font-family="Georgia,serif" font-size="34">Mitu</text><text x="504" y="385" fill="#5B746C" font-family="Arial,sans-serif" font-size="19">Narrow silhouette</text><text x="504" y="413" fill="#5B746C" font-family="Arial,sans-serif" font-size="19">Teal cotton · rust dupatta</text><text x="504" y="452" fill="#7D8777" font-family="Arial,sans-serif" font-size="17">Guarded → open</text>
    <text x="1260" y="349" fill="{P}" font-family="Georgia,serif" font-size="34">Amena</text><text x="1260" y="385" fill="#5B746C" font-family="Arial,sans-serif" font-size="19">Soft, grounded shape</text><text x="1260" y="413" fill="#5B746C" font-family="Arial,sans-serif" font-size="19">Worn cotton sari</text><text x="1260" y="452" fill="#7D8777" font-family="Arial,sans-serif" font-size="17">Quiet strength</text>
    <text x="95" y="845" fill="{P}" font-family="Arial,sans-serif" font-size="19" letter-spacing="2">PROPOSED COLOUR SYSTEM</text>
    <g transform="translate(95 872)"><rect width="74" height="42" rx="6" fill="#283B42"/><rect x="90" width="74" height="42" rx="6" fill="#648F89"/><rect x="180" width="74" height="42" rx="6" fill="#B95F49"/><rect x="270" width="74" height="42" rx="6" fill="#D5A94F"/><rect x="360" width="74" height="42" rx="6" fill="#748B5F"/></g>
    <text x="770" y="859" fill="#5B746C" font-family="Arial,sans-serif" font-size="20">Exploration only · not a full character approval pack</text><text x="770" y="895" fill="#5B746C" font-family="Arial,sans-serif" font-size="18">Turnarounds, expressions, props, environments and final rigs still pending.</text>
    </svg>'''
    Path('approvals/character_designs/early_mitu_amena.svg').write_text(s,encoding='utf8')
    print('Draft written: approvals/character_designs/early_mitu_amena.svg')
