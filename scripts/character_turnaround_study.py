"""Early, original vector facial turnarounds; not approved production models."""
from pathlib import Path
P='#283B42'
def face(character,view):
    elder=character=='Amena'; skin='#B98667' if elder else '#BF8B6C'; hair='#59615B' if elder else '#29363A'; top='#73907B' if elder else '#678E88'; scarf='#D0C5A3' if elder else '#B95F49'; shade='#9D6F59' if elder else '#A87459'
    bun_x=187 if view=='front' else 65
    back=f'<ellipse cx="{bun_x}" cy="169" rx="27" ry="34" fill="{hair}" stroke="{P}" stroke-width="4"/>'
    torso=f'<path d="M39 300 Q56 258 99 255 L111 238 L149 238 L163 255 Q207 259 222 300 L226 331 L35 331Z" fill="{top}" stroke="{P}" stroke-width="4"/><path d="M79 259 Q94 250 104 249 Q119 274 140 282 Q160 271 168 251 L183 261 Q169 292 141 301 Q102 290 79 259Z" fill="{scarf}"/>'
    neck=f'<path d="M108 217 L107 255 Q128 270 151 252 L151 213Z" fill="{skin}" stroke="{P}" stroke-width="4"/>'
    crease=f'<path d="M89 163 q7 4 15 3 M151 166 q7 1 13 -3 M113 121 q17 -3 32 0" fill="none" stroke="{shade}" stroke-width="2"/>' if elder else ''
    if view=='front':
      head=f'''<path d="M63 138 Q51 66 102 48 Q137 32 173 51 Q198 67 194 120 L189 166 Q185 218 149 232 Q125 245 99 231 Q65 216 64 170Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M69 126 Q68 66 127 66 Q187 65 188 126 L184 169 Q181 210 151 223 Q128 235 104 223 Q75 209 72 169Z" fill="{skin}" stroke="{P}" stroke-width="4"/>
      <path d="M68 126 Q64 73 95 61 Q133 43 166 64 Q188 76 188 111 Q148 99 127 86 Q100 111 68 126Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M89 127 Q101 120 112 126 M146 126 Q159 120 171 127" fill="none" stroke="{P}" stroke-width="3"/>
      <ellipse cx="102" cy="145" rx="12" ry="7" fill="#F2E3D2" stroke="{P}" stroke-width="2"/><ellipse cx="158" cy="145" rx="12" ry="7" fill="#F2E3D2" stroke="{P}" stroke-width="2"/><circle cx="103" cy="145" r="4" fill="{P}"/><circle cx="157" cy="145" r="4" fill="{P}"/>
      <path d="M130 147 q-6 19 3 22 l6 -1" fill="none" stroke="{shade}" stroke-width="3"/><path d="M112 189 Q130 196 148 188" fill="none" stroke="{P}" stroke-width="3"/>{crease}<circle cx="70" cy="169" r="4" fill="#D5A94F"/><circle cx="187" cy="169" r="4" fill="#D5A94F"/>'''
    elif view=='three-quarter':
      head=f'''<path d="M65 129 Q60 68 108 50 Q147 37 178 60 Q197 77 192 126 L185 175 Q178 220 142 231 Q105 232 78 211 Q59 191 65 129Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M80 117 Q87 68 143 68 Q180 72 184 114 L190 146 L184 162 L183 175 Q179 207 151 222 Q126 233 100 219 Q81 204 80 177 L69 168 Q62 160 65 149 Q69 137 81 143Z" fill="{skin}" stroke="{P}" stroke-width="4"/>
      <path d="M78 137 Q69 91 93 68 Q117 45 150 56 Q178 63 183 103 Q147 99 121 82 Q106 111 78 123Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M109 128 Q119 122 130 126 M154 125 Q162 121 171 125" fill="none" stroke="{P}" stroke-width="3"/>
      <ellipse cx="119" cy="145" rx="11" ry="7" fill="#F2E3D2" stroke="{P}" stroke-width="2"/><ellipse cx="163" cy="144" rx="8" ry="6" fill="#F2E3D2" stroke="{P}" stroke-width="2"/><circle cx="122" cy="145" r="4" fill="{P}"/><circle cx="165" cy="144" r="3.5" fill="{P}"/>
      <path d="M151 147 Q148 165 157 168 L163 167 M131 189 Q147 195 163 187" fill="none" stroke="{shade}" stroke-width="3"/>
      {f'<path d="M105 163 q8 3 15 2 M157 164 q8 2 12 -2" fill="none" stroke="{shade}" stroke-width="2"/>' if elder else ''}<circle cx="75" cy="170" r="4" fill="#D5A94F"/>'''
    else:
      head=f'''<path d="M65 128 Q62 66 111 50 Q150 38 179 65 Q195 79 191 137 L182 183 Q178 220 145 230 Q105 235 79 214 Q63 198 65 128Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M88 112 Q94 71 140 70 Q175 74 179 107 L179 126 Q181 137 194 151 Q198 156 188 160 L180 162 L180 174 Q178 207 153 220 Q126 232 101 217 L91 199 L88 176 Q76 177 72 164 Q69 148 83 145Z" fill="{skin}" stroke="{P}" stroke-width="4"/>
      <path d="M86 140 Q74 96 98 70 Q122 45 151 56 Q174 64 179 105 Q151 98 130 82 Q117 111 86 123Z" fill="{hair}" stroke="{P}" stroke-width="4"/>
      <path d="M143 125 Q155 120 168 126" fill="none" stroke="{P}" stroke-width="3"/><path d="M144 145 Q157 136 170 143 Q160 152 145 148Z" fill="#F2E3D2" stroke="{P}" stroke-width="2"/><circle cx="162" cy="144" r="4" fill="{P}"/>
      <path d="M165 187 Q174 191 181 186" fill="none" stroke="{P}" stroke-width="3"/>{f'<path d="M141 162 q8 3 17 2" fill="none" stroke="{shade}" stroke-width="2"/>' if elder else ''}<circle cx="80" cy="170" r="4" fill="#D5A94F"/>'''
    return f'<g stroke-linejoin="round" stroke-linecap="round">{back}{neck}{torso}{head}</g>'
blocks=[]
for r,name in enumerate(('Mitu','Amena')):
 for c,(view,label) in enumerate((('front','FRONT'),('three-quarter','THREE-QUARTER'),('profile','PROFILE'))):
    x=40+c*390;y=120+r*415
    blocks.append(f'<g transform="translate({x} {y})"><rect width="370" height="390" rx="18" fill="#F7EDE0"/><text x="20" y="34" font-family="sans-serif" font-size="17" fill="#58766D">{name.upper()} · {label}</text><g transform="translate(55 38) scale(1.02)">{face(name,view)}</g></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1000" viewBox="0 0 1200 1000"><rect width="1200" height="1000" fill="#EDE1CA"/><text x="45" y="56" font-family="Georgia,serif" font-size="36" fill="{P}">Mitu &amp; Amena · face turnaround exploration</text><text x="46" y="88" font-family="sans-serif" font-size="17" fill="#58766D">Original vectors · style-direction review only · not yet a final model sheet</text>{''.join(blocks)}<text x="45" y="974" font-family="sans-serif" font-size="16" fill="#58766D">Profiles, anatomy and likeness still need refinement; expressions, full-body views and rigs remain in progress.</text></svg>'''
Path('approvals/character_designs/mitu_amena_turnaround_study.svg').write_text(svg,encoding='utf8')
