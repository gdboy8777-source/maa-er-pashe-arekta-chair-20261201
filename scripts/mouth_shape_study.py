"""Original visual shape library; not a phoneme/timing map or final rig."""
from pathlib import Path
P='#283B42'
shapes=[
 ('Rest',f'<path d="M88 76 Q110 83 132 76" fill="none" stroke="{P}" stroke-width="4"/>'),
 ('Pressed',f'<path d="M88 77 Q110 75 132 77" fill="none" stroke="{P}" stroke-width="5"/>'),
 ('Small open',f'<path d="M98 76 Q110 70 122 76 Q122 89 110 90 Q98 89 98 76Z" fill="#703E3C" stroke="{P}" stroke-width="3"/>'),
 ('Open',f'<path d="M88 76 Q110 68 132 76 Q130 101 110 103 Q90 101 88 76Z" fill="#703E3C" stroke="{P}" stroke-width="3"/><path d="M93 78 Q110 74 127 78 L126 82 Q110 85 94 82Z" fill="#F4E6D2"/>'),
 ('Wide',f'<path d="M80 76 Q110 70 140 76 Q136 93 110 95 Q84 93 80 76Z" fill="#703E3C" stroke="{P}" stroke-width="3"/><path d="M85 77 Q110 74 135 77 L131 82 Q110 85 89 82Z" fill="#F4E6D2"/>'),
 ('Round',f'<ellipse cx="110" cy="84" rx="12" ry="15" fill="#703E3C" stroke="{P}" stroke-width="3"/>'),
 ('Teeth',f'<path d="M84 76 Q110 70 136 76 L130 89 Q110 94 90 89Z" fill="#F4E6D2" stroke="{P}" stroke-width="3"/><path d="M90 83 Q110 85 130 83" fill="none" stroke="#B59D8B" stroke-width="1.5"/>'),
 ('Lower lip',f'<path d="M88 76 Q110 72 132 76 L127 82 Q110 84 93 82Z" fill="#F4E6D2" stroke="{P}" stroke-width="3"/><path d="M93 87 Q110 94 127 87" fill="none" stroke="{P}" stroke-width="3"/>')]
parts=[]
for row,(name,skin) in enumerate([('Mitu','#BF8B6C'),('Amena','#B98667')]):
 for i,(label,shape) in enumerate(shapes):
  x=35+i*195;y=145+row*200
  parts.append(f'<g transform="translate({x} {y})"><rect width="180" height="170" rx="16" fill="#F7EDE0"/><path d="M34 25 Q90 8 146 25 L146 107 Q90 136 34 107Z" fill="{skin}"/><g transform="translate(-20 -3)">{shape}</g><text x="90" y="151" text-anchor="middle" font-family="sans-serif" font-size="15" fill="{P}">{label}</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="570" viewBox="0 0 1600 570"><rect width="1600" height="570" fill="#EDE1CA"/><text x="36" y="52" fill="{P}" font-family="Georgia,serif" font-size="35">Dialogue mouth shapes · exploratory</text><text x="38" y="84" fill="#58766D" font-family="sans-serif" font-size="17">Mouth shape vocabulary, not phoneme mapping or recorded-audio alignment</text><text x="36" y="132" fill="{P}" font-family="sans-serif" font-size="17">MITU</text><text x="36" y="332" fill="{P}" font-family="sans-serif" font-size="17">AMENA</text>{''.join(parts)}<text x="37" y="535" fill="#58766D" font-family="sans-serif" font-size="16">Only character dialogue uses lip-sync. Voice-over narration leaves the visible character's mouth at rest unless acting requires otherwise.</text></svg>'''
Path('approvals/character_designs/dialogue_mouth_shape_study.svg').write_text(svg,encoding='utf8')
