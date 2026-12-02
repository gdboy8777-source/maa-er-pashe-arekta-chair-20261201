"""Original mature Bengali editorial character exploration in procedural SVG.
No third-party drawings or AI imagery. Static design review only.
"""
from pathlib import Path
INK='#38353a'; BG='#f1f0ed'; WHITE='#fffdfa'
# Stable default; the review selects three reproducible boil drawings.
INK_FRAME=0
cast={
 'mitu':dict(name='MITU',desc='Mitu · soft oval, observant',skin='#deb09d',hair='#302d30',clothes='#687b9a',detail='#d7baac'),
 'amena':dict(name='AMENA',desc='Amena · softly rounded, resilient',skin='#d6a18a',hair='#595358',clothes='#946f72',detail='#e4ccbc'),
 'anwar':dict(name='ANWAR',desc='Anwar · rounded broad face',skin='#d09d88',hair='#393438',clothes='#73828d',detail='#d8c2a6'),
 'karim':dict(name='KARIM',desc='Karim · tall features, reserved',skin='#e0ad96',hair='#858389',clothes='#d9d3c8',detail='#b7ad98')}

# Flat character colours and original vector eye marks; no raster assets.
PALETTES={
 'mitu':('#dfb3a0','#c9907b','#b47d6a','#93a4bd','#687b9a','#536984','#5b4d51','#302d30','#252328','#705047'),
 'amena':('#d5a996','#b98169','#a46f5b','#c09b99','#946f72','#7e5e64','#868086','#595358','#403b40','#6e5047'),
 'anwar':('#d09f8c','#b47e69','#9f6c59','#a4b2ba','#73828d','#5a6872','#5d5051','#393438','#292629','#584641'),
 'karim':('#ddb09b','#c59077','#ac7865','#f1ece2','#d9d3c8','#bdb5a8','#b8b7b9','#858389','#646167','#68554e')}

def svg_defs():
 # Quiet, small-scale woven patterns in user-space coordinates. Flat colour underneath.
 patterns={
  'mitu':'<path d="M0 2h3 M5 2h4 M2 7h4 M8 7h2" stroke="#d9e0e9" stroke-width=".7" opacity=".25"/><path d="M2 0v2 M7 5v3" stroke="#283c52" stroke-width=".5" opacity=".12"/>',
  'amena':'<path d="M0 1h4 M6 1h3 M2 5h4 M7 5h3 M0 9h3 M5 9h4" stroke="#eedddb" stroke-width=".65" opacity=".24"/><path d="M2 2v2 M7 6v2" stroke="#493e48" stroke-width=".5" opacity=".12"/>',
  'anwar':'<path d="M1 0v4 M1 6v3 M6 2v4 M6 8v2" stroke="#e0e9e9" stroke-width=".65" opacity=".23"/><path d="M3 3h2 M7 8h2" stroke="#2d3c48" stroke-width=".5" opacity=".12"/>',
  'karim':'<path d="M0 2h3 M5 2h4 M2 7h3 M7 7h2 M2 3v2 M7 7v2" stroke="#79786f" stroke-width=".6" opacity=".22"/>'}
 return '<defs>'+''.join(f'<pattern id="fabric-{n}" patternUnits="userSpaceOnUse" width="10" height="10">{p}</pattern>' for n,p in patterns.items())+'</defs>'

def iris(x,y,n):
 # Single black pupil only: no coloured iris or catchlight.
 x+= {'mitu':0.7,'amena':-0.6,'anwar':0.3,'karim':-0.7}[n]
 r=4.2 if n in ('mitu','amena') else 3.8
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#24211f"/>'

def eye(x,y,r,n,m):
 # Circular eye with a gently lowered upper lid. Drawing is original SVG.
 import math
 depth={'neutral':-.65,'concern':-.44,'sad':-.20,'warm':-.48}[m]*r
 d=math.sqrt(r*r-depth*depth)
 # Skin-coloured crescent is confined by the same circular arc; draw the pupil first.
 lid=f'M{x-d:.2f} {y+depth:.2f} A{r} {r} 0 0 1 {x+d:.2f} {y+depth:.2f} Q{x} {y+depth+1.2:.2f} {x-d:.2f} {y+depth:.2f}Z'
 edge=f'M{x-d:.2f} {y+depth:.2f} Q{x} {y+depth+1.2:.2f} {x+d:.2f} {y+depth:.2f}'
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}"/>{iris(x,y,n)}<path d="{lid}" fill="{cast[n]["skin"]}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.5"/>{pressure_arc((x-d,y+depth),(x,y+depth+1.2),(x+d,y+depth),seed=f"lid-{n}-{x}-{m}",base=1.15,extra=.55)}'

def feminine_eye_details(x, y, r, side, n, mood):
 # Rounded eyes stay rounded; tapered outward lashes follow the moving lid.
 import math
 direction=-1 if side=='left' else 1
 depth={'neutral':-.65,'concern':-.44,'sad':-.20,'warm':-.48}[mood]*r
 d=math.sqrt(r*r-depth*depth)
 x0=x+direction*d; y0=y+depth
 col='#44383d'
 # Fine tapered curved lash strokes and a short, gentle outer corner flick.
 return (f'<path d="M{x0-direction*3:.2f} {y0+.3:.2f} Q{x0-direction*2:.2f} {y0-2.2:.2f} {x0-direction*2.5:.2f} {y0-4.0:.2f} M{x0-direction*1:.2f} {y0+.2:.2f} Q{x0+direction*1:.2f} {y0-1.7:.2f} {x0+direction*1:.2f} {y0-4.6:.2f} M{x0:.2f} {y0+.9:.2f} Q{x0+direction*3:.2f} {y0-.2:.2f} {x0+direction*4:.2f} {y0-3:.2f}" fill="none" stroke="{col}" stroke-width="1.25" stroke-linecap="round"/>'
         f'<path d="M{x0-direction*2:.2f} {y0+.2:.2f} Q{x0+direction*2:.2f} {y0+1:.2f} {x0+direction*4.8:.2f} {y0-1.0:.2f} Q{x0+direction*2:.2f} {y0+2.3:.2f} {x0-direction*2:.2f} {y0+1.3:.2f}Z" fill="{col}"/>')

def pressure_arc(p0, p1, p2, seed, base=2.25, extra=1.1):
 # Reproducible, gently irregular pressure: a different profile per drawn segment.
 # Fixed seeds keep the contours consistent across expressions and animation frames.
 import math, random
 rng=random.Random(seed)
 peaks=[(rng.uniform(.16,.84),rng.uniform(.11,.27),rng.uniform(.45,1)) for _ in range(3)]
 # Six related drawings, each a restrained and independent hand-ink variation.
 # Cyclic neighbor blending prevents harsh jumps and visible synchronized pulsing.
 values=[[rng.uniform(-1,1) for _ in range(3)] for _ in range(6)]
 f=INK_FRAME%6
 offsets=[.18*values[(f-1)%6][k]+.64*values[f][k]+.18*values[(f+1)%6][k] for k in range(3)]
 left=[]; right=[]
 for i in range(33):
  t=i/32; u=1-t
  x=u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0]
  y=u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]
  dx=2*(u*(p1[0]-p0[0])+t*(p2[0]-p1[0]))
  dy=2*(u*(p1[1]-p0[1])+t*(p2[1]-p1[1]))
  length=math.hypot(dx,dy) or 1
  varying=sum(h*math.exp(-((t-c)/spread)**2) for c,spread,h in peaks)
  edge=math.sin(math.pi*t)**.7
  variation=offsets[0]*u*u+2*offsets[1]*u*t+offsets[2]*t*t
  w=(base+extra*min(1,varying)*edge+.18*variation*edge)/2
  # Tiny normal shifts only in the ink; the colour, pose and chin stay fixed.
  drift=.30*variation*edge
  x-=dy/length*drift; y+=dx/length*drift
  left.append((x-dy/length*w,y+dx/length*w));right.append((x+dy/length*w,y-dx/length*w))
 points=left+list(reversed(right))
 d='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in points)+' Z'
 return f'<path d="{d}" fill="{INK}"/>'

def ink_pressure_face(n):
 # Weight lives on the sides only: keep the entire chin/jaw line light.
 curves={
  'mitu':[((149,58),(149,82),(138,99)),((76,99),(66,82),(66,58))],
  'amena':[((165,62),(170,85),(155,103)),((58,102),(42,85),(46,62))],
  'anwar':[((163,86),(161,105),(147,113)),((65,113),(50,105),(48,86))],
  'karim':[((140,86),(138,109),(121,119)),((90,119),(73,109),(71,86))]}
 return ''.join(pressure_arc(*curve,seed=f'face-{n}-{i}',base=1.85,extra=.85) for i,curve in enumerate(curves[n]))

def ink_pressure_body(n):
 curves={
  'mitu':[((133,158),(137.5,202),(142,246)),((135,256),(105,262),(75,256))],
  'amena':[((141,166),(142,203),(151,272)),((142,283),(105,283),(68,283))],
  'anwar':[((149,162),(149,202),(149,242)),((138,255),(105,260),(72,255))],
  'karim':[((139,166),(140,202),(141,238)),((129,256),(105,260),(81,256))]}
 return ''.join(pressure_arc(*curve,seed=f'body-{n}-{i}',base=1.8,extra=.85) for i,curve in enumerate(curves[n]))

def ink_pressure_hair(n):
 # Follow existing hair Beziers; leave the jaw area entirely untouched.
 curves={
  'mitu':[((65,62),(58,33),(80,20)),((80,20),(105,8),(128,21)),((128,21),(148,29),(149,56))],
  'amena':[((45,62),(43,35),(67,24)),((67,24),(87,14),(105,25)),((105,25),(124,14),(144,25)),((144,25),(166,35),(166,61))],
  'anwar':[((48,60),(44,38),(61,23)),((61,23),(76,11),(104,19)),((104,19),(132,14),(151,27)),((151,27),(163,34),(164,54))],
  'karim':[((68,59),(61,37),(75,24)),((75,24),(89,13),(105,20)),((105,20),(121,14),(135,25)),((135,25),(146,35),(145,56))]}
 return ''.join(pressure_arc(*curve,seed=f'hair-{n}-{i}',base=1.95,extra=.75) for i,curve in enumerate(curves[n]))

def pressure_brows(path,n,mood):
 import re
 strokes=re.findall(r'M([\d.]+) ([\d.]+) Q([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',path)
 assert len(strokes)==2
 paths=[]
 for i,stroke in enumerate(strokes):
  v=list(map(float,stroke)); curve=((v[0],v[1]),(v[2],v[3]),(v[4],v[5]))
  paths.append(pressure_arc(*curve,seed=f'brow-{n}-{mood}-{i}',base=1.1,extra=1.5 if n=='anwar' else 1.0))
 return ''.join(paths)

def female_lips(n,m):
 # Flat, soft two-plane lip shapes; no glossy gradients or heavy lipstick outline.
 import math
 neutral={'mitu':((94,96),(105,95),(117,96)), 'amena':((93,97),(106,100),(120,96))}
 expressions={'concern':((95,100),(106,92),(118,100)),
              'sad':((96,102),(106,95),(117,102)),
              'warm':((92,94),(105,106),(121,93))}
 p0,p1,p2=neutral[n] if m=='neutral' else expressions[m]
 center=[]; top=[]; bottom=[]
 for i in range(25):
  t=i/24; u=1-t
  x=u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0]
  y=u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]
  shape=math.sin(math.pi*t)**.8
  bow=1-.27*math.exp(-((t-.5)/.12)**2)
  center.append((x,y)); top.append((x,y-1.75*shape*bow)); bottom.append((x,y+2.35*shape))
 def path(points):
  return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in points)+' Z'
 upper=path(center+list(reversed(top)));lower=path(center+list(reversed(bottom)))
 upper_col='#ac7077' if n=='mitu' else '#a5676e'
 lower_col='#d59998' if n=='mitu' else '#c78a8b'
 line_col='#9d6570' if n=='mitu' else '#96616a'
 line=f'M{p0[0]} {p0[1]} Q{p1[0]} {p1[1]} {p2[0]} {p2[1]}'
 return f'<path d="{upper}" fill="{upper_col}"/><path d="{lower}" fill="{lower_col}"/><path d="{line}" fill="none" stroke="{line_col}" stroke-width="1.05" stroke-linecap="round"/>'

def head(n,m='neutral'):
 d=cast[n]; s=d['skin']; h=d['hair']
 # A soft sari veil is behind Amena's head; the face remains unobstructed.
 veil=''; veil_front=''
 if n=='amena':
  veil=f'<path d="M39 78 Q30 36 55 19 Q74 5 105 11 Q136 5 157 19 Q180 35 172 78 Q171 84 166 85 Q161 84 163 77 Q172 42 151 27 Q134 15 105 20 Q77 15 59 27 Q38 42 48 77 Q49 84 45 85 Q40 85 39 78Z" fill="{d["clothes"]}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
  veil_front=f'<path d="M45 60 Q43 35 67 24 Q87 14 105 25 Q124 14 144 25 Q166 35 166 60 Q147 53 132 42 Q117 32 105 34 Q92 31 79 41 Q64 52 45 60Z" fill="{d["clothes"]}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M47 57 Q64 49 79 39 Q94 28 105 31 Q118 29 133 40 Q148 51 164 57" fill="none" stroke="{d["detail"]}" stroke-width="2.2" stroke-linecap="round"/>'
 # Four distinct facial silhouettes and feature systems; no neck.
 if n=='mitu':
  back=f'<ellipse cx="142" cy="87" rx="16" ry="19" fill="{h}" stroke="{INK}" stroke-width="2.6"/>'
  face='M66 58 Q64 26 103 22 Q145 22 149 58 Q149 82 138 99 Q127 118 108 118 Q88 118 76 99 Q66 82 66 58Z'
  ears=f'<ellipse cx="64" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/><ellipse cx="149" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
  hair=f'<path d="M65 62 Q58 33 80 20 Q105 8 128 21 Q148 29 149 56 Q136 54 127 48 Q119 41 113 42 Q99 53 65 62Z" fill="{h}" stroke="{INK}" stroke-width="2.0"/><path d="M75 37 Q89 24 105 24 M145 50 Q151 54 149 61" fill="none" stroke="#79635b" stroke-width="1.5" stroke-linecap="round"/>'
  eye_positions=(82,128,69,9.8)
  nose='M103 72 Q99 80 101 83 Q104 87 110 83'
  brows={'neutral':'M72 56 Q81 51 90 55 M119 55 Q128 51 138 55','concern':'M72 57 Q79 47 90 51 M119 51 Q131 47 138 57','sad':'M72 59 Q79 48 90 51 M119 51 Q131 48 138 59','warm':'M72 55 Q81 50 90 55 M119 55 Q129 50 138 55'}
 elif n=='amena':
  back=f'<ellipse cx="151" cy="86" rx="16" ry="17" fill="{h}" stroke="{INK}" stroke-width="2.6"/>'
  face='M46 62 Q44 31 73 26 Q106 18 138 27 Q166 34 165 62 Q170 85 155 103 Q138 120 106 119 Q75 119 58 102 Q42 85 46 62Z'
  ears=f'<ellipse cx="45" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/><ellipse cx="166" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
  hair=f'<path d="M45 62 Q43 35 67 24 Q87 14 105 25 Q124 14 144 25 Q166 35 166 61 Q136 58 114 46 Q105 41 97 46 Q74 57 45 62Z" fill="{h}" stroke="{INK}" stroke-width="2.0"/><path d="M59 42 Q71 30 86 30 M125 30 Q143 30 153 42" fill="none" stroke="#b0a79f" stroke-width="2"/>'
  eye_positions=(75,137,70,9.2)
  nose='M102 74 Q99 80 99 83 Q99 88 105 89 Q111 89 112 85'
  brows={'neutral':'M63 58 Q74 54 85 59 M125 59 Q137 54 149 58','concern':'M63 61 Q73 50 86 55 M125 55 Q138 50 149 61','sad':'M63 62 Q72 49 86 54 M125 54 Q139 49 149 62','warm':'M63 58 Q74 53 85 59 M125 59 Q137 53 149 58'}
 elif n=='anwar':
  back=''; face='M47 53 Q48 29 70 26 L143 26 Q164 29 165 53 L163 86 Q161 105 147 113 Q106 120 65 113 Q50 105 48 86Z'
  ears=f'<ellipse cx="49" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/><ellipse cx="163" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
  hair=f'<path d="M48 60 Q44 38 61 23 Q76 11 104 19 Q132 14 151 27 Q163 34 164 54 Q144 50 130 43 Q124 40 118 43 Q90 53 48 60Z" fill="{h}" stroke="{INK}" stroke-width="2.0"/>'
  eye_positions=(74,137,70,8.1)
  nose='M103 70 Q99 78 98 83 Q97 89 105 89 Q110 90 113 86'
  brows={'neutral':'M60 57 Q73 53 86 57 M124 57 Q137 53 150 57','concern':'M60 58 Q73 47 87 53 M123 53 Q137 47 150 58','sad':'M60 60 Q73 49 87 53 M123 53 Q137 49 150 60','warm':'M60 57 Q73 52 86 57 M124 57 Q137 52 150 57'}
 else:
  back=''; face='M71 48 Q73 21 105 19 Q137 21 141 48 L140 86 Q138 109 121 119 Q105 127 90 119 Q73 109 71 86Z'
  ears=f'<ellipse cx="68" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/><ellipse cx="145" cy="74" rx="7.5" ry="10" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
  hair=f'<path d="M68 59 Q61 37 75 24 Q89 13 105 20 Q121 14 135 25 Q146 35 145 56 Q138 54 134 44 Q130 37 124 36 Q120 36 118 40 Q114 32 105 31 Q96 32 93 40 Q90 36 86 36 Q79 37 76 47 Q74 54 68 59Z" fill="{h}" stroke="{INK}" stroke-width="2.0"/><path d="M79 31 Q87 25 95 26 M116 25 Q127 26 134 32" fill="none" stroke="#c0bcb4" stroke-width="2"/>'
  eye_positions=(82,128,70,8.3)
  nose='M103 68 Q98 78 98 85 Q98 93 106 92 Q110 92 113 89'
  brows={'neutral':'M72 56 Q81 53 91 56 M118 56 Q128 53 138 56','concern':'M72 58 Q81 49 91 53 M118 53 Q128 49 138 58','sad':'M72 60 Q81 49 91 53 M118 53 Q128 49 138 60','warm':'M72 55 Q81 52 91 56 M118 56 Q128 52 138 55'}
 # Circular eyes stay circular in every expression; brows and mouth carry acting.
 lx,rx,ey,rad=eye_positions
 eyes=eye(lx,ey,rad,n,m)+eye(rx,ey,rad,n,m)
 if n in ('mitu','amena'):
  eyes+=feminine_eye_details(lx,ey,rad,'left',n,m)+feminine_eye_details(rx,ey,rad,'right',n,m)
 mouth={'neutral':'M94 97 Q106 99 119 95','concern':'M95 100 Q106 92 118 100','sad':'M96 102 Q106 95 117 102','warm':'M92 94 Q105 106 121 93'}[m]
 if m=='neutral':
  mouth={'mitu':'M94 96 Q105 95 117 96','amena':'M93 97 Q106 100 120 96','anwar':'M95 101 Q106 102 117 100','karim':'M94 98 Q106 97 118 99'}[n]
 if n=='anwar':
  mouth={'neutral':'M95 101 Q106 103 117 100','concern':'M95 103 Q106 98 117 103','sad':'M95 104 Q106 98 117 104','warm':'M93 99 Q106 107 119 99'}[m]
 brows_path=pressure_brows(brows[m],n,m)
 features=f'{brows_path}{eyes}<path d="{nose}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
 if n in ('mitu','amena'):
  features+=female_lips(n,m)
 else:
  features+=f'<path d="{mouth}" fill="none" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>'

 if n=='mitu': features+=f'<circle cx="60" cy="82" r="2.5" fill="#d2ad6a" stroke="{INK}" stroke-width=".65"/><circle cx="153" cy="82" r="2.5" fill="#d2ad6a" stroke="{INK}" stroke-width=".65"/>'
 if n=='mitu': features+='<g fill="#c47478" opacity=".24"><ellipse cx="79" cy="87" rx="6.5" ry="2.6"/><ellipse cx="132" cy="87" rx="6.5" ry="2.6"/></g>'
 if n=='amena': features+=f'<circle cx="114.5" cy="84.4" r="1.65" fill="#d4ae6b" stroke="{INK}" stroke-width=".55"/>'
 if n=='amena': features+='<g fill="#c26c72" opacity=".22"><ellipse cx="68" cy="94" rx="7" ry="2.6"/><ellipse cx="144" cy="94" rx="7" ry="2.6"/></g>'
 if n=='anwar': features+=f'<path d="M88 92 Q96 87 103 89 Q106 91 109 89 Q117 87 124 92 Q118 95 109 93 Q106 92 103 93 Q94 95 88 92Z" fill="{INK}"/>'
 if n=='karim': features+=f'<g fill="none" stroke="{INK}" stroke-width="2.7"><ellipse cx="81.5" cy="71" rx="15" ry="12"/><ellipse cx="128.5" cy="71" rx="15" ry="12"/><path d="M96 69 Q105 65 114 69"/></g><path d="M73 89 q7 3 12 0 M127 89 q6 3 12 0 M88 94 q-2 4 0 7 M121 94 q2 4 0 7" stroke="#936f5c" stroke-width="1.5" fill="none"/><path d="M93 52 Q105 50 117 52 M96 48 Q105 47 114 48" fill="none" stroke="#a77860" stroke-width="1.2"/>'
 if n=='amena': features+=f'<path d="M94 48 Q105 46 116 48 M96 51 Q105 49 114 51" fill="none" stroke="#9a6d60" stroke-width="1.1"/><path d="M58 85 Q66 90 75 88 M136 88 Q145 90 153 85 M66 78 Q75 81 84 78 M127 78 Q137 81 146 78 M87 92 Q84 96 86 101 M124 92 Q127 96 125 101"  stroke="#976c58" stroke-width="1.5" fill="none"/><circle cx="41" cy="83" r="2.6" fill="#d8b667"/><circle cx="170" cy="83" r="2.6" fill="#d8b667"/>'
 ear_inner={
  'mitu':'M60 70 Q57 73 60 77 M153 70 Q156 73 153 77',
  'amena':'M41 70 Q38 73 41 77 M170 70 Q173 73 170 77',
  'anwar':'M45 70 Q42 73 45 77 M167 70 Q170 73 167 77',
  'karim':'M64 70 Q61 73 64 77 M149 70 Q152 73 149 77'}[n]
 return f'<g stroke-linejoin="round">{veil}{back}{ears}<path d="{face}" fill="{s}" stroke="{INK}" stroke-width="1.9"/>{ink_pressure_face(n)}<path d="{ear_inner}" fill="none" stroke="#8e5f4e" stroke-width="1.7" stroke-linecap="round"/>{hair}{ink_pressure_hair(n)}{veil_front}{features}</g>'

def body(n, pose="base"):
 d=cast[n]; s=d['skin']; c=d['clothes']; a=d['detail']
 if n=='mitu':
  # Soft tapered trapezoid: a simple tunic silhouette.
  shape='M87 147 Q105 142 123 147 Q132 149 133 158 L142 246 Q143 254 135 256 Q105 262 75 256 Q67 254 68 246 L77 158 Q78 149 87 147Z'
  decoration=f'<path d="M87 150 Q91 162 105 164 Q119 162 123 150" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/><path d="M121 151 Q127 154 127 161 L130 237 Q130 242 135 242" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/>'
 elif n=='amena':
  # Softly flared sari silhouette with a level hem.
  shape='M79 149 Q105 142 131 149 Q140 152 141 166 Q142 203 151 272 Q152 283 142 283 L68 283 Q58 283 59 272 Q68 203 69 166 Q70 152 79 149Z'
  decoration=f'<path d="M128 153 Q117 178 102 197 Q84 219 69 231" fill="none" stroke="{a}" stroke-width="9" stroke-linecap="round"/><path d="M71 275 L139 275" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
 elif n=='anwar':
  # Rounded broad rectangle.
  shape='M76 147 Q105 141 135 147 Q149 149 149 162 L149 242 Q149 254 138 255 Q105 260 72 255 Q61 254 61 242 L61 162 Q61 149 76 147Z'
  decoration=f'<path d="M91 150 Q93 158 105 161 Q117 158 119 150 M105 161 V205" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="109" cy="175" r="1.8" fill="{INK}"/><circle cx="109" cy="188" r="1.8" fill="{INK}"/><rect x="122" y="173" width="15" height="16" rx="3" fill="none" stroke="#71808a" stroke-width="1.5"/>'
 else:
  # Narrow capsule / rounded rectangle for Karim.
  shape='M87 146 Q105 142 123 146 Q138 149 139 166 L141 238 Q141 254 129 256 Q105 260 81 256 Q69 254 69 238 L71 166 Q72 149 87 146Z'
  decoration=f'<path d="M93 150 Q95 157 105 160 Q115 157 117 150 M105 160 V202" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="109" cy="174" r="1.8" fill="{INK}"/><circle cx="109" cy="188" r="1.8" fill="{INK}"/><rect x="120" y="174" width="14" height="15" rx="3" fill="none" stroke="#aaa398" stroke-width="1.5"/><path d="M127 169 V180" stroke="#718d83" stroke-width="2.5" stroke-linecap="round"/>'
 # Rounded limbs behind costume; sleeves are character-specific.
 if n=='mitu':
  limbs='M79 161 Q60 177 55 207 M132 161 Q148 178 155 207 M89 254 L89 299 M122 254 L122 299'
  sleeves='M79 161 Q65 172 60 193 M132 161 Q148 178 153 200'
  hands=f'<ellipse cx="55" cy="208" rx="8.5" ry="6.5" transform="rotate(-25 55 208)" fill="{s}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="155" cy="208" rx="8.5" ry="6.5" transform="rotate(20 155 208)" fill="{s}" stroke="{INK}" stroke-width="2.4"/>'
 elif n=='amena':
  limbs='M71 161 Q57 180 47 194 M140 161 Q155 176 166 186 M88 262 L88 299 M124 262 L124 299'
  sleeves='M71 161 Q57 179 51 189 M140 161 Q155 176 162 183'
  hands=f'<ellipse cx="46" cy="194" rx="8.5" ry="6.5" transform="rotate(-22 46 194)" fill="{s}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="167" cy="186" rx="8.5" ry="6.5" transform="rotate(25 167 186)" fill="{s}" stroke="{INK}" stroke-width="2.4"/>'
 elif n=='anwar':
  limbs='M68 162 Q52 179 47 210 M143 162 Q159 179 165 210 M89 253 L89 299 M123 253 L123 299'
  sleeves='M68 162 Q52 179 49 204 M143 162 Q159 179 163 204'
  hands=f'<ellipse cx="47" cy="211" rx="8.5" ry="6.5" transform="rotate(-15 47 211)" fill="{s}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="165" cy="211" rx="8.5" ry="6.5" transform="rotate(15 165 211)" fill="{s}" stroke="{INK}" stroke-width="2.4"/>'
 else:
  limbs='M79 160 Q60 177 54 205 M132 162 Q149 179 157 205 M89 254 L89 299 M123 254 L123 299'
  sleeves='M79 160 Q61 177 55 199 M132 162 Q148 179 155 199'
  hands=f'<ellipse cx="54" cy="206" rx="8.5" ry="6.5" transform="rotate(-20 54 206)" fill="{s}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="157" cy="206" rx="8.5" ry="6.5" transform="rotate(18 157 206)" fill="{s}" stroke="{INK}" stroke-width="2.4"/>'
 if pose=='listening':
  alternate={
   'mitu':('M79 161 Q59 173 47 177 M132 161 Q150 177 157 205 M89 254 L89 299 M122 254 L122 299','M79 161 Q62 171 53 175 M132 161 Q149 177 155 198',47,177,157,205),
   'amena':('M71 161 Q56 178 49 201 M140 161 Q157 169 168 166 M88 262 L88 299 M124 262 L124 299','M71 161 Q57 177 51 195 M140 161 Q156 170 163 168',49,201,168,166),
   'anwar':('M68 162 Q50 171 43 166 M143 162 Q160 182 163 209 M89 253 L89 299 M123 253 L123 299','M68 162 Q53 171 48 168 M143 162 Q159 182 162 203',43,166,163,209),
   'karim':('M72 160 Q58 177 52 205 M139 162 Q156 178 163 203 M89 254 L89 299 M123 254 L123 299','M72 160 Q58 177 53 199 M139 162 Q155 179 162 197',52,205,163,203)}
  limbs,sleeves,x1,y1,x2,y2=alternate[n]
  hands=f'<ellipse cx="{x1}" cy="{y1}" rx="8.5" ry="6.5" fill="{s}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{x2}" cy="{y2}" rx="8.5" ry="6.5" fill="{s}" stroke="{INK}" stroke-width="2.4"/>'
 # Lengthen each arm from its own shoulder without enlarging oval hands.
 import re
 from xml.etree import ElementTree as ET
 parts=limbs.split(' M')
 assert len(parts)==4
 arm_parts=[parts[0], 'M'+parts[1]]
 sleeve_parts=sleeves.split(' M'); sleeve_parts[1]='M'+sleeve_parts[1]
 roots=[]
 for piece in arm_parts:
  match=re.match(r'M([\d.]+) ([\d.]+)',piece)
  roots.append(tuple(map(float,match.groups())))
 def extend_point(x,y,side):
  ox,oy=roots[side];return ox+(x-ox)*1.18, oy+(y-oy)*1.18
 def extend_path(path,side):
  def change(match):
   x,y=extend_point(float(match.group(1)),float(match.group(2)),side)
   return f'{x:.2f} {y:.2f}'
  return re.sub(r'(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)',change,path)
 arms=' '.join(extend_path(p,i) for i,p in enumerate(arm_parts))
 sleeves=' '.join(extend_path(p,i) for i,p in enumerate(sleeve_parts))
 # Move each hand to its extended endpoint, but keep its oval dimensions.
 container=ET.fromstring('<g>'+hands+'</g>'); new_hands=[]
 for i,elem in enumerate(container):
  x,y=extend_point(float(elem.attrib['cx']),float(elem.attrib['cy']),i)
  elem.set('cx',f'{x:.2f}');elem.set('cy',f'{y:.2f}')
  if 'transform' in elem.attrib:
   angle=re.match(r'rotate\((-?[\d.]+)',elem.attrib['transform']).group(1)
   elem.set('transform',f'rotate({angle} {x:.2f} {y:.2f})')
  new_hands.append(ET.tostring(elem,encoding='unicode'))
 hands=''.join(new_hands)
 # Jewellery follows the extended wrists, without stretching the bangles.
 bangles=''; points=[]
 if n=='mitu': points=[(54,181),(155,199)] if pose=='listening' else [(57,200),(153,200)]
 elif n=='amena': points=[(51,193),(161,170)] if pose=='listening' else [(49,188),(163,181)]
 for i,(x,y) in enumerate(points):
  x,y=extend_point(x,y,i)
  bangles+=f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="7" ry="2.5" fill="none" stroke="#c9a65d" stroke-width="2.2"/>'
 legs='M'+parts[2]+' M'+parts[3]
 leg_colour={'mitu':'#e5ddd5','amena':s,'anwar':'#56636e','karim':'#747c79'}[n]
 left_foot=89 if n!='amena' else 88
 right_foot=122 if n=='mitu' else (124 if n=='amena' else 123)
 lines=f'''<path d="{legs}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="{legs}" fill="none" stroke="{leg_colour}" stroke-width="12" stroke-linecap="round"/><ellipse cx="{left_foot-2}" cy="301" rx="13" ry="7.5" fill="#645349" stroke="{INK}" stroke-width="2.5"/><ellipse cx="{right_foot+2}" cy="301" rx="13" ry="7.5" fill="#645349" stroke="{INK}" stroke-width="2.5"/><path d="{arms}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="{arms}" fill="none" stroke="{s}" stroke-width="10" stroke-linecap="round"/><path d="{sleeves}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="{sleeves}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>{bangles}{hands}'''
 # Small character-specific head inclination preserves the neckless design.
 inclination={'mitu':-3,'amena':2,'anwar':0,'karim':-3}[n]
 return f'<g stroke-linecap="round" stroke-linejoin="round"><g transform="translate(105 145) scale(.72 .78) translate(-105 -145)">{lines}<path d="{shape}" fill="{c}"/><path d="{shape}" fill="url(#fabric-{n})"/><path d="{shape}" fill="none" stroke="{INK}" stroke-width="1.85"/>{ink_pressure_body(n)}{decoration}</g><g transform="translate(105 149) rotate({inclination}) scale(1.35) translate(-105 -120)">{head(n, {'mitu':'neutral','amena':'neutral','anwar':'neutral','karim':'neutral'}[n])}</g></g>'

cards=[]
for i,n in enumerate(cast):
 d=cast[n];expr=[]
 for j,mood in enumerate(['neutral','concern','sad','warm']):
  expr.append(f'<g transform="translate({18+j*83} 518)"><rect width="78" height="105" rx="10" fill="#ece9e6"/><g transform="translate(-1 3) scale(.375)">{head(n,mood)}</g><text x="39" y="93" text-anchor="middle" font-family="Arial,sans-serif" font-size="9" fill="#718077">{mood}</text></g>')
 cards.append(f'<g transform="translate({30+385*i} 120)"><rect width="360" height="655" rx="18" fill="#fffdf9" stroke="#ded3c0"/><text x="22" y="40" font-family="Arial,sans-serif" font-size="22" font-weight="bold" fill="{INK}">{d["name"]}</text><text x="22" y="62" font-family="Arial,sans-serif" font-size="13" fill="#718077">{d["desc"]}</text><path d="M112 425 H226" stroke="#d9d5cf" stroke-width="1.6" stroke-linecap="round"/><g transform="translate(42 100) scale(1.20)">{body(n)}</g><text x="20" y="510" font-family="Arial,sans-serif" font-size="10" letter-spacing="1.2" fill="#77867a">FACE / EMOTION EXPLORATION</text>{"".join(expr)}<text x="20" y="643" font-family="Arial,sans-serif" font-size="11" fill="#8a958c">Original SVG · static working draft</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="830" viewBox="0 0 1600 830">{svg_defs()}<rect width="1600" height="830" fill="#efefed"/><text x="32" y="52" font-family="Georgia,serif" font-size="37" fill="{INK}">Family cast · mature editorial direction</text><text x="34" y="84" font-family="Arial,sans-serif" font-size="15" fill="#6f8175">ADULT STORYTELLING  /  EXPRESSIVE CARICATURE  /  ORIGINAL CODE-BUILT SVG</text>{''.join(cards)}<text x="32" y="808" font-family="Arial,sans-serif" font-size="14" fill="#728276">Design approval draft only · other views, acting and audio-timed rig remain unfinished.</text></svg>'''
p=Path('approvals/character_designs/editorial_family_cast.svg');p.write_text(svg,encoding='utf-8');print(p)
