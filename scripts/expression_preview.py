"""Initial, original two-character expression exploration; not an approved rig."""
from pathlib import Path
INK='#283B42'
labels=['Neutral','Happy','Sad','Angry','Worried','Surprised','Embarrassed','Crying','Relief']

def face(kind,emotion):
    older=kind=='Amena'; skin='#B98667' if older else '#BF8B6C'; hair='#67706A' if older else '#29363A'
    browpaths={
      'Neutral':('M-35 -16 q10 -5 19 0','M16 -16 q10 -5 19 0'),
      'Happy':('M-35 -16 q9 -5 19 -1','M16 -17 q10 -4 19 1'),
      'Sad':('M-35 -17 q10 -1 19 -7','M16 -24 q10 6 19 7'),
      'Angry':('M-35 -23 l19 6','M16 -17 l19 -6'),
      'Worried':('M-35 -17 q10 1 19 -8','M16 -25 q10 9 19 8'),
      'Surprised':('M-35 -27 q10 -6 19 -2','M16 -29 q10 -4 19 2'),
      'Embarrassed':('M-35 -17 q10 2 19 -6','M16 -23 q10 7 19 6'),
      'Crying':('M-35 -17 q10 -1 19 -8','M16 -25 q10 7 19 8'),
      'Relief':('M-35 -16 q10 -5 19 0','M16 -16 q10 -5 19 0')}
    left,right=browpaths[emotion]
    closed=emotion in ['Happy','Crying','Relief']
    eyes=(f'<path d="M-34 -4 q8 6 16 0 M18 -4 q8 6 16 0" stroke="{INK}" stroke-width="3" fill="none"/>' if closed else f'<ellipse cx="-26" cy="-3" rx="8" ry="5.6" fill="#F3E6D7" stroke="{INK}" stroke-width="2"/><ellipse cx="26" cy="-3" rx="8" ry="5.6" fill="#F3E6D7" stroke="{INK}" stroke-width="2"/><circle cx="-26" cy="-3" r="3.6" fill="{INK}"/><circle cx="26" cy="-3" r="3.6" fill="{INK}"/>')
    mouths={'Neutral':'M-12 26 q12 4 24 0','Happy':'M-13 23 q13 12 26 0','Sad':'M-12 30 q12 -8 24 0','Angry':'M-12 28 l24 -2','Worried':'M-12 28 q6 -4 12 0 q6 4 12 0','Surprised':'M0 23 q-7 0 -7 8 q0 8 7 8 q7 0 7 -8 q0 -8 -7 -8Z','Embarrassed':'M-10 28 q10 4 20 0','Crying':'M-10 31 q10 -7 20 0','Relief':'M-12 25 q12 9 24 0'}
    marks=f'<path d="M-35 8 q6 3 12 1 M24 9 q6 2 12 -1" stroke="#976F58" stroke-width="1.8" fill="none"/>' if older else ''
    tears='<path d="M-37 3 Q-42 14 -38 20 Q-34 24 -30 20 Q-28 17 -32 10Z M32 4 Q28 15 32 20 Q36 23 40 19 Q42 15 37 8Z" fill="#A3CDD0" opacity=".9"/>' if emotion=='Crying' else ''
    return f'''<g stroke-linecap="round" stroke-linejoin="round"><ellipse cx="44" cy="-2" rx="17" ry="19" fill="{hair}" stroke="{INK}" stroke-width="3"/><path d="M-52 -10 Q-54 -57 -10 -65 Q24 -72 44 -48 Q55 -35 50 -9 L45 24 Q41 48 15 57 Q-10 66 -33 52 Q-51 40 -52 13Z" fill="{skin}" stroke="{INK}" stroke-width="3.5"/><path d="M-52 -10 Q-55 -53 -15 -64 Q23 -74 43 -50 Q50 -41 50 -26 Q29 -35 4 -46 Q-17 -25 -52 -20Z" fill="{hair}" stroke="{INK}" stroke-width="3.5"/><path d="{left} {right}" fill="none" stroke="{INK}" stroke-width="3.2"/>{eyes}<path d="M0 -3 Q-3 10 2 12 L6 12" stroke="#986D58" stroke-width="2" fill="none"/><path d="{mouths[emotion]}" fill="{'#7B4B45' if emotion=='Surprised' else 'none'}" stroke="{INK}" stroke-width="2.8"/>{marks}{tears}</g>'''

cells=[]
for row,kind in enumerate(('Mitu','Amena')):
  y=190+row*390
  cells.append(f'<text x="74" y="{y-25}" font-family="Georgia,serif" font-size="29" fill="{INK}">{kind}</text>')
  for i,label in enumerate(labels):
    x=85+i*164
    cells.append(f'<rect x="{x}" y="{y}" width="147" height="250" rx="15" fill="#F6ECE0"/><g transform="translate({x+74} {y+102})">{face(kind,label)}</g><text x="{x+74}" y="{y+218}" text-anchor="middle" fill="#627D75" font-family="Arial,sans-serif" font-size="16">{label}</text>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="#EDE1CA"/><text x="74" y="70" font-family="Georgia,serif" font-size="42" font-weight="bold" fill="{INK}">Expressions with intention</text><text x="76" y="109" font-family="Arial,sans-serif" font-size="18" letter-spacing="2" fill="#67867C">EARLY DESIGN EXPLORATION · NOT APPROVED</text>{''.join(cells)}<text x="74" y="957" font-family="Arial,sans-serif" font-size="18" fill="#627D75">Draft facial vocabulary only. Full turnarounds, acting, lip shapes and remaining cast are still pending.</text></svg>'''
Path('approvals/character_designs/early_expression_study.svg').write_text(svg,encoding='utf8')
print('Initial two-character expression exploration written.')
