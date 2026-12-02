"""Original code-drawn front, three-quarter, profile and back design exploration.
Static study only: not a production turnaround or a rig.
"""
from pathlib import Path
from editorial_family_cast import cast, INK, WHITE, svg_defs, body, female_lips

# Different head widths retain the front-view character silhouettes.
WIDTH={'mitu':.98,'amena':1.35,'anwar':1.31,'karim':.86}

def xform_head(n, angle):
    d=cast[n]; skin=d['skin']; hair=d['hair']; cloth=d['clothes']; trim=d['detail']
    k=WIDTH[n]
    def eye(x,y,r):
        # Keep round eyes truly round after character-specific head scaling.
        markup=(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/>'
                f'<circle cx="{x+.5}" cy="{y}" r="{r*.42:.2f}" fill="#24211f"/>'
                f'<path d="M{x-r*.82:.1f} {y-r*.56:.1f} Q{x} {y-r*1.08:.1f} {x+r*.82:.1f} {y-r*.56:.1f}" fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>')
        return f'<g transform="translate({x} {y}) scale({1/k:.5f} 1) translate({-x} {-y})">{markup}</g>'
    def lashes(x,y,r):
        marks=f'<path d="M{x+r*.68:.1f} {y-r*.65:.1f} q2 -1 2 -3 M{x+r*.82:.1f} {y-r*.45:.1f} q3 -1 3 -3" fill="none" stroke="{INK}" stroke-width="1.05" stroke-linecap="round"/>'
        return f'<g transform="translate({x} {y}) scale({1/k:.5f} 1) translate({-x} {-y})">{marks}</g>'
    age=n in ('amena','karim')
    earring=n in ('mitu','amena')
    if angle=='three-quarter':
        # The near ear, asymmetrical hairline, unequal eye sizes and offset nose
        # are drawn as a real three-quarter construction, not a flattened front.
        outline={
            'mitu':'M66 58 Q68 29 102 23 Q136 21 146 48 Q150 58 150 68 Q149 87 140 102 Q129 118 106 119 Q84 118 73 102 Q64 86 66 58Z',
            'amena':'M64 59 Q65 31 102 24 Q139 22 149 49 Q153 61 150 77 Q147 100 136 109 Q123 120 105 119 Q82 118 70 102 Q61 86 64 59Z',
            'anwar':'M65 57 Q66 31 89 26 Q112 20 134 27 Q148 32 150 54 L149 86 Q147 105 136 113 Q109 119 80 113 Q67 105 66 86Z',
            'karim':'M69 58 Q70 29 102 23 Q133 22 144 48 Q147 60 147 76 Q145 97 135 108 Q123 120 106 120 Q87 118 77 105 Q68 89 69 58Z'}[n]
        ear=f'<ellipse cx="66" cy="75" rx="7.5" ry="10" fill="{skin}" stroke="{INK}" stroke-width="1.8"/><path d="M63 72 q-3 3 0 7" fill="none" stroke="#a47765" stroke-width="1.2"/>'
        bun=f'<ellipse cx="66" cy="88" rx="13" ry="17" fill="{hair}" stroke="{INK}" stroke-width="1.8"/>' if n in ('mitu','amena') else ''
        fringe={'mitu':'M65 61 Q59 34 77 22 Q95 11 116 20 Q143 21 148 53 Q135 50 128 44 Q124 39 119 40 Q101 51 65 61Z',
                'amena':'M65 61 Q61 35 80 24 Q96 16 107 24 Q124 16 137 26 Q149 37 148 57 Q132 54 116 44 Q110 41 104 45 Q86 55 65 61Z',
                'anwar':'M65 61 Q61 37 76 24 Q90 13 110 19 Q128 16 140 27 Q149 36 148 55 Q132 51 121 43 Q112 42 104 46 Q85 54 65 61Z',
                'karim':'M66 60 Q60 39 74 25 Q90 13 105 19 Q119 14 134 26 Q144 34 145 53 Q139 50 136 43 Q132 37 127 38 Q123 38 121 41 Q117 33 109 33 Q99 34 96 41 Q91 36 85 38 Q75 40 72 50 Q70 57 66 60Z'}[n]
        h=f'<path d="{fringe}" fill="{hair}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>'
        veil=''
        if n=='amena':
            veil=f'<path d="M63 57 Q58 34 78 20 Q97 11 108 19 Q125 12 140 23 Q153 34 151 57 Q134 51 119 37 Q110 31 105 33 Q91 33 79 43 Q71 50 63 57Z" fill="{cloth}" stroke="{INK}" stroke-width="1.8"/><path d="M65 54 Q78 43 89 37 Q100 30 105 31 Q112 29 121 36 Q137 49 149 54" fill="none" stroke="{trim}" stroke-width="2"/>'
        near={'mitu':9.2,'amena':8.6,'anwar':8.1,'karim':8.0}[n]
        far=near*.78
        eyes=eye(94,69,near)+eye(131,69,far)
        if earring: eyes+=lashes(94,69,near)+lashes(131,69,far)
        nose=f'<path d="M117 70 Q114 78 114 82 Q114 87 120 87 Q123 87 125 84" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
        if earring:
            mouth=f'<g transform="translate(9 0)">{female_lips(n,"neutral")}</g>'
            blush='<ellipse cx="85" cy="88" rx="5.5" ry="2.5" fill="#c77f7f" opacity=".22"/>'
            jewelry=f'<circle cx="62" cy="84" r="2.5" fill="#d2ad6a" stroke="{INK}" stroke-width=".6"/>'
            if n=='amena': jewelry+=f'<circle cx="126" cy="84" r="1.5" fill="#d4ae6b" stroke="{INK}" stroke-width=".5"/>'
        else:
            mouth=f'<path d="M108 98 Q119 99 128 99" fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/>';blush='';jewelry=''
        extra=''
        if n=='anwar': extra=f'<path d="M107 93 Q113 88 119 90 Q123 90 127 89 Q132 89 136 92 Q129 95 120 93 Q112 95 107 93Z" fill="{INK}"/>'
        if n=='karim': extra=f'<g fill="none" stroke="{INK}" stroke-width="2.5"><ellipse cx="94" cy="70" rx="13" ry="11"/><ellipse cx="130" cy="70" rx="11" ry="10"/><path d="M107 69 Q112 66 119 69 M81 68 L68 65"/></g>'
        if age: extra+=f'<path d="M94 52 Q104 50 113 52 M82 86 q5 3 9 1 M106 92 q-2 4 -1 7 M132 91 q2 4 1 7" fill="none" stroke="#986d60" stroke-width="1.1" stroke-linecap="round"/>'
        brow=f'<path d="M83 56 Q94 52 103 56 M122 56 Q130 52 138 56" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        content=bun+ear+f'<path d="{outline}" fill="{skin}" stroke="{INK}" stroke-width="1.9"/>'+h+veil+brow+eyes+nose+mouth+blush+jewelry+extra
    elif angle=='profile':
        # Right-facing actual profile with one eye, projected rounded nose and one ear.
        bun=f'<ellipse cx="71" cy="84" rx="14" ry="17" fill="{hair}" stroke="{INK}" stroke-width="1.8"/>' if n in ('mitu','amena') else ''
        outline={
            'mitu':'M72 56 Q71 29 105 23 Q134 21 142 45 Q145 54 144 65 Q145 71 149 74 Q153 76 151 78 Q149 80 146 81 Q145 86 145 91 Q147 95 144 99 Q139 114 121 118 Q103 122 87 111 Q72 102 70 85 Q68 71 72 56Z',
            'amena':'M70 57 Q70 29 103 23 Q134 21 143 45 Q146 54 145 65 Q145 71 150 74 Q154 76 152 79 Q150 81 146 81 Q145 85 145 91 Q148 95 145 99 Q138 116 120 119 Q101 122 85 110 Q69 98 68 82 Q67 69 70 57Z',
            'anwar':'M71 54 Q71 29 103 23 Q134 22 142 45 Q145 54 144 65 Q145 71 150 74 Q153 76 151 79 Q149 80 146 81 Q145 86 145 90 Q148 94 145 98 Q142 110 132 115 Q110 120 87 114 Q73 108 70 90 Q68 72 71 54Z',
            'karim':'M73 53 Q72 29 105 22 Q133 21 141 45 Q144 54 143 65 Q144 71 149 74 Q152 76 150 79 Q148 80 145 82 Q144 87 144 91 Q147 95 143 99 Q138 113 121 120 Q104 125 88 113 Q73 103 72 85 Q70 70 73 53Z'}[n]
        ear=f'<ellipse cx="80" cy="73" rx="8" ry="10" fill="{skin}" stroke="{INK}" stroke-width="1.8"/><path d="M78 69 q-3 3 0 8" fill="none" stroke="#a47765" stroke-width="1.2"/>'
        hair_shape={'mitu':'M70 65 Q62 37 80 23 Q99 12 119 20 Q141 24 143 53 Q133 49 128 44 Q123 40 117 42 Q101 51 90 52 Q84 54 84 64Z',
                    'amena':'M70 63 Q65 39 82 25 Q96 16 110 23 Q124 18 135 28 Q143 37 143 57 Q126 53 115 44 Q110 41 105 43 Q94 50 85 51 Q82 60 80 64Z',
                    'anwar':'M70 63 Q65 37 80 24 Q95 13 113 20 Q133 20 141 35 Q144 44 143 56 Q126 50 115 43 Q102 48 89 51 Q84 55 82 63Z',
                    'karim':'M71 62 Q65 39 79 24 Q93 14 106 20 Q122 16 134 27 Q143 36 142 52 Q136 48 133 42 Q129 37 124 39 Q120 39 118 42 Q112 33 104 34 Q93 34 88 43 Q82 47 81 61Z'}[n]
        h=f'<path d="{hair_shape}" fill="{hair}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>'
        veil=''
        if n=='amena':
            veil=f'<path d="M69 61 Q63 38 80 23 Q97 12 111 18 Q127 15 140 29 Q147 39 146 57 Q132 52 117 39 Q111 34 104 35 Q91 34 80 47 Q75 52 69 61Z" fill="{cloth}" stroke="{INK}" stroke-width="1.8"/><path d="M72 56 Q86 39 99 34 Q110 29 119 36 Q134 48 144 53" fill="none" stroke="{trim}" stroke-width="2"/>'
        near={'mitu':8.7,'amena':8.1,'anwar':7.6,'karim':7.7}[n]
        eyes=eye(124,69,near)
        if earring:eyes+=lashes(124,69,near)
        brow=f'<path d="M114 56 Q124 52 133 56" stroke="{INK}" stroke-width="1.9" fill="none" stroke-linecap="round"/>'
        mouth_col='#a16a72' if earring else INK
        mouth=f'<path d="M127 97 Q135 98 142 97" fill="none" stroke="{mouth_col}" stroke-width="2" stroke-linecap="round"/>'
        if earring: mouth+=f'<path d="M129 98 Q135 99.7 140 98" fill="none" stroke="#d39495" stroke-width="1.5" stroke-linecap="round"/>'
        extra=f'<circle cx="78" cy="83" r="2.5" fill="#d2ad6a" stroke="{INK}" stroke-width=".6"/>' if earring else ''
        if n=='amena':extra+=f'<circle cx="147" cy="80" r="1.5" fill="#d4ae6b" stroke="{INK}" stroke-width=".5"/>'
        if n=='anwar':extra+=f'<path d="M128 91 Q136 87 145 91 Q139 94 128 93Z" fill="{INK}"/>'
        if n=='karim':extra+=f'<g fill="none" stroke="{INK}" stroke-width="2.4"><ellipse cx="124" cy="70" rx="14" ry="10.5"/><path d="M110 68 L86 66"/></g>'
        if age:extra+=f'<path d="M105 51 q7 -2 13 0 M105 88 q6 2 10 0 M124 92 q-2 4 -1 7" fill="none" stroke="#986d60" stroke-width="1.1" stroke-linecap="round"/>'
        # Ear is drawn over the head so it remains visible in profile.
        content=bun+f'<path d="{outline}" fill="{skin}" stroke="{INK}" stroke-width="1.9"/>'+h+veil+ear+brow+eyes+mouth+extra
    else: # back
        # Hair silhouette is fully opaque: no facial features show through the back.
        bun=f'<ellipse cx="128" cy="88" rx="15" ry="18" fill="{hair}" stroke="{INK}" stroke-width="1.9"/>' if n in ('mitu','amena') else ''
        outer={'mitu':'M65 65 Q62 28 84 20 Q105 11 128 21 Q149 31 147 64 Q146 95 133 109 Q121 121 104 120 Q86 119 76 107 Q64 91 65 65Z',
               'amena':'M62 62 Q59 33 79 23 Q105 12 130 23 Q151 33 148 62 Q150 90 136 106 Q124 119 105 119 Q84 119 72 106 Q58 90 62 62Z',
               'anwar':'M62 55 Q61 32 80 23 Q105 14 130 23 Q150 31 149 55 L147 90 Q144 108 131 114 Q105 120 79 114 Q65 107 63 90Z',
               'karim':'M70 54 Q68 29 84 22 Q105 14 125 22 Q142 29 141 54 L140 86 Q137 109 121 119 Q105 126 90 119 Q73 109 71 86Z'}[n]
        ears=f'<ellipse cx="63" cy="74" rx="7" ry="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/><ellipse cx="148" cy="74" rx="7" ry="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/>'
        if n=='karim':ears=f'<ellipse cx="70" cy="74" rx="7" ry="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/><ellipse cx="141" cy="74" rx="7" ry="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/>'
        fill=cloth if n=='amena' else hair
        rear=f'<path d="{outer}" fill="{fill}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>'
        if n=='amena':rear+=f'<path d="M71 49 Q76 29 105 26 Q134 29 141 49" fill="none" stroke="{trim}" stroke-width="2.2"/><path d="M77 78 Q81 93 91 103 M133 78 Q130 92 121 102" fill="none" stroke="{trim}" opacity=".38" stroke-width="1.2"/>'
        elif n=='mitu':rear+=f'<path d="M77 42 Q89 28 106 27" fill="none" stroke="#79635b" stroke-width="1.4" stroke-linecap="round"/><ellipse cx="106" cy="89" rx="16" ry="14" fill="#3d3639" stroke="{INK}" stroke-width="1.5"/><path d="M96 88 Q104 80 113 87 M100 95 Q108 99 114 92" fill="none" stroke="#79635b" stroke-width="1.1" stroke-linecap="round"/>'
        elif n=='anwar':rear+=f'<path d="M64 92 Q85 99 105 99 Q127 99 147 92 Q144 108 131 114 Q105 120 79 114 Q65 107 64 88Z" fill="{skin}"/><path d="M64 92 Q85 99 105 99 Q127 99 147 92" fill="none" stroke="{INK}" stroke-width="1.5"/>'
        elif n=='karim':rear+=f'<path d="M73 94 Q87 99 105 99 Q124 99 138 94 Q136 109 121 119 Q105 126 90 119 Q75 109 73 90Z" fill="{skin}"/><path d="M73 94 Q87 99 105 99 Q124 99 138 94" fill="none" stroke="{INK}" stroke-width="1.4"/><path d="M80 38 Q91 27 104 27 M112 27 Q125 29 133 39" fill="none" stroke="#bcbab5" stroke-width="1.5"/>' 
        if earring:
            rear+=f'<circle cx="63" cy="83" r="2" fill="#d2ad6a" stroke="{INK}" stroke-width=".5"/><circle cx="148" cy="83" r="2" fill="#d2ad6a" stroke="{INK}" stroke-width=".5"/>'
        content=bun+ears+rear
    return f'<g transform="translate(105 149) scale(1.35) translate(-105 -120)"><g transform="translate(105 0) scale({k} 1) translate(-105 0)" stroke-linejoin="round">{content}</g></g>'

def angled_body(n, angle):
    d=cast[n]; skin=d['skin']; cloth=d['clothes']; trim=d['detail']; side=angle=='profile'; back=angle=='back'
    hem=283 if n=='amena' else 256
    w=29 if side else (40 if angle=='three-quarter' else 45)
    low=w+(6 if n in ('mitu','amena') else 0)
    bottom=hem
    shape=f'M{105-w+10} 148 Q105 143 {105+w-10} 148 Q{105+w} 151 {105+w} 164 L{105+low} {bottom-10} Q{105+low+1} {bottom} {105+low-8} {bottom} Q105 {bottom+3} {105-low+8} {bottom} Q{105-low-1} {bottom} {105-low} {bottom-10} L{105-w} 164 Q{105-w} 151 {105-w+10} 148Z'
    legcol={'mitu':'#e5ddd5','amena':skin,'anwar':'#56636e','karim':'#747c79'}[n]
    # Narrow overlapping profile legs, separated just enough for clarity.
    legs=[98,112] if side else [89,123]
    limb=''.join(f'<path d="M{x} {bottom-2} L{x} 299" stroke="{INK}" stroke-width="17" stroke-linecap="round"/><path d="M{x} {bottom-2} L{x} 299" stroke="{legcol}" stroke-width="11" stroke-linecap="round"/><ellipse cx="{x+4 if side else x}" cy="301" rx="12" ry="7" fill="#645349" stroke="{INK}" stroke-width="2"/>' for x in legs)
    # One near arm in profile; both arms in the three-quarter and back views.
    if side:
        shoulders=[(105-w+5,161,105-w-10,209 if n=='amena' else 220)]
    elif n=='amena':
        shoulders=[(105-w+7,161,105-w-16,201),(105+w-7,161,105+w+17,191)]
    else:
        shoulders=[(105-w+7,161,105-w-17,219),(105+w-7,161,105+w+16,219)]
    arms=''
    for idx,(sx,sy,hx,hy) in enumerate(shoulders):
        midx=(sx+hx)/2; midy=(sy+hy)/2-3
        arms+=f'<path d="M{sx} {sy} Q{midx} {midy} {hx} {hy}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M{sx} {sy} Q{midx} {midy} {hx} {hy}" fill="none" stroke="{cloth}" stroke-width="11" stroke-linecap="round"/><ellipse cx="{hx}" cy="{hy+1}" rx="8.5" ry="6.5" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
        if n in ('mitu','amena'):arms+=f'<ellipse cx="{hx+2 if idx==0 else hx-2}" cy="{hy-6}" rx="6.5" ry="2.2" fill="none" stroke="#c9a65d" stroke-width="1.8"/>'
    decoration=''
    if n=='amena':
        if back: decoration=f'<path d="M{105-w+12} 151 Q105 163 {105+w-12} 151 Q{105+w-15} 181 {105+w-24} 206 Q105 214 {105-w+24} 206 Q{105-w+15} 181 {105-w+12} 151Z" fill="{trim}" opacity=".24"/><path d="M{105+w-12} 151 Q{105+w-15} 187 {105+w-24} 206" fill="none" stroke="{trim}" stroke-width="4" stroke-linecap="round"/>'
        else: decoration=f'<path d="M{105+w-12} 153 Q105 195 {105-low+12} 230" fill="none" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>'
        decoration+=f'<path d="M{105-low+10} 275 L{105+low-10} 275" stroke="{trim}" stroke-width="3" stroke-linecap="round"/>'
    elif n=='mitu':
        if back:decoration=f'<path d="M{105+w-13} 151 Q{105+w-8} 168 {105+w-10} 226" fill="none" stroke="{trim}" stroke-width="6" stroke-linecap="round"/>'
        else:decoration=f'<path d="M{105-w+14} 150 Q105 166 {105+w-14} 150 M{105+w-13} 153 Q{105+w-8} 177 {105+w-8} 230" fill="none" stroke="{trim}" stroke-width="6" stroke-linecap="round"/>'
    elif not back and not side:
        decoration=f'<path d="M105 162 V203" stroke="{INK}" stroke-width="1.5"/><circle cx="109" cy="176" r="1.7" fill="{INK}"/><circle cx="109" cy="189" r="1.7" fill="{INK}"/>'
        if n=='anwar':decoration+=f'<rect x="117" y="175" width="12" height="13" rx="2" fill="none" stroke="#71808a" stroke-width="1.3"/>'
        if n=='karim':decoration+=f'<path d="M121 169 v13" stroke="#718d83" stroke-width="2" stroke-linecap="round"/>'
    # Far arms are behind the torso; one nearer profile arm is placed over it.
    garment=f'<path d="{shape}" fill="{cloth}"/><path d="{shape}" fill="url(#fabric-{n})"/><path d="{shape}" fill="none" stroke="{INK}" stroke-width="1.9"/>{decoration}'
    parts=limb+(garment+arms if side else arms+garment)
    return f'<g transform="translate(105 145) scale(.72 .78) translate(-105 -145)">{parts}</g>{xform_head(n,angle)}'

angles=[('FRONT','front'),('THREE-QUARTER','three-quarter'),('RIGHT PROFILE','profile'),('BACK','back')]
rows=[]
individual_rows=[]
for row,n in enumerate(cast):
    character_cells=[]
    y=105+row*345
    for j,(label,view) in enumerate(angles):
        x=20+j*365
        figure=body(n) if view=='front' else angled_body(n,view)
        cell=f'<g transform="translate({x} {y})"><rect width="345" height="326" rx="14" fill="#fffdf9" stroke="#ded4c2"/><text x="17" y="27" font-family="Arial,sans-serif" font-size="15" font-weight="bold" fill="{INK}">{cast[n]["name"]} · {label}</text><path d="M19 113 H326 M19 188 H326" stroke="#e2e0da" stroke-width="1" stroke-dasharray="3 5"/><path d="M103 302 H243" stroke="#d9d5cf" stroke-width="1.5"/><g transform="translate(68 34) scale(.98)">{figure}</g></g>'
        rows.append(cell)
        character_cells.append(cell.replace(f'translate({x} {y})',f'translate({x} 75)',1))
    individual_rows.append((n, ''.join(character_cells)))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1490 1500" width="1490" height="1500">{svg_defs()}<rect width="1490" height="1500" fill="#efefed"/><text x="20" y="47" font-family="Georgia,serif" font-size="34" fill="{INK}">Family turnaround · working study</text><text x="22" y="78" font-family="Arial,sans-serif" font-size="14" fill="#66796e">ORIGINAL SVG · 4 VIEWS PER CHARACTER · STATIC DESIGN EXPLORATION, NOT A FINAL MODEL SHEET</text>{''.join(rows)}<text x="22" y="1490" font-family="Arial,sans-serif" font-size="13" fill="#66796e">Four static directional drawings · guides are approximate · likeness and costume continuity under review.</text></svg>'''
out=Path('approvals/character_designs/family_turnaround_study.svg');out.write_text(svg,encoding='utf8')
# Per-character, full-resolution review sheets derived from the SAME vector paths.
individual=[]
for n,cells in individual_rows:
    sheet=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1490 420" width="1490" height="420">{svg_defs()}<rect width="1490" height="420" fill="#efefed"/><text x="20" y="47" font-family="Georgia,serif" font-size="29" fill="{INK}">{cast[n]["name"]} · four-view construction study</text>{cells}</svg>'
    Path(f'approvals/character_designs/turnaround_{n}.svg').write_text(sheet,encoding='utf8')
    individual.append(f'<h2>{cast[n]["name"]} · বিস্তারিত</h2><div class="sheet">{sheet}</div>')

html='''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Character turnaround খসড়া</title><style>body{margin:0;background:#efefed;color:#343d39;font-family:system-ui,sans-serif}main{max-width:1500px;margin:auto;padding:22px}p{line-height:1.7}.sheet{overflow:auto;background:#efefed}.sheet svg{display:block;width:100%;min-width:900px;height:auto}button{background:#fffdf9;border:1px solid #bcb8aa;border-radius:8px;padding:8px 14px;cursor:pointer}.note{background:#fffdf9;border-left:4px solid #ae6a4c;padding:12px 18px}</style></head><body><main><h1>Character turnaround · খসড়া</h1><p>মিতু, আমেনা, আনোয়ার ও করিমের front, তিন-চতুর্থাংশ, ডান পাশ এবং পিছনের ভিউ। মাথার গড়ন ও চোখের মিল, hairstyle/ঘোমটা, পোশাক ও accessories বিভিন্ন ভিউতে আরও সামঞ্জস্যপূর্ণ করা হয়েছে। হালকা dashed রেখা চোখ ও কাঁধের আনুমানিক alignment guide।</p><p><button onclick="document.querySelectorAll('.sheet svg').forEach(x=>x.style.minWidth='900px')">Fit</button> <button onclick="document.querySelectorAll('.sheet svg').forEach(x=>x.style.minWidth='1800px')">বড় করে দেখো</button></p><div class="sheet">'''+svg+'''</div><p>নিচে প্রতিটি চরিত্র আলাদা করে বড় আকারে দেওয়া আছে, যাতে মুখ ও পোশাকের মিল খেয়াল করা যায়।</p>'''+''.join(individual)+'''<p class="note"><b>Review draft:</b> এগুলো হাতে কোড করা static SVG study। এগুলো অনুমোদনের জন্য static study। সূক্ষ্ম cross-view likeness, exact registration, ঘোমটার বাস্তব drape ও বস্তু ধরার হাত আরও পরিমার্জন করতে হবে; full rotation, rig ও animation এখনো তৈরি হয়নি।</p></main></body></html>'''
Path('approvals/family_turnaround_review.html').write_text(html,encoding='utf8')
print(out)
