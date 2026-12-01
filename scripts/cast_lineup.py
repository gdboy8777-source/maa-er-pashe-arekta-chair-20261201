"""Original exploratory SVG cast lineup; unapproved and not production rigs."""
from pathlib import Path
from design_preview import person
ink='#283B42'
def man(kind):
    # Custom silhouettes/hair/costume shapes; normalized standing height about 410.
    spec={
      'anwar': dict(skin='#B77D5E',hair='#34393A',shirt='#BC9B76',trouser='#668077',wide=0,glasses=False,mustache=True,old=False),
      'karim': dict(skin='#BC896A',hair='#74766E',shirt='#DDD0B5',trouser='#6C7772',wide=1,glasses=True,mustache=False,old=True),
      'mahbub':dict(skin='#B57D5F',hair='#303A39',shirt='#708F89',trouser='#746D62',wide=0,glasses=False,mustache=False,old=False),
      'rakib':dict(skin='#BA8063',hair='#273739',shirt='#A58E78',trouser='#536C6A',wide=-1,glasses=False,mustache=False,old=False),
    }[kind]
    skin,hair,shirt,trous=(spec[k] for k in ('skin','hair','shirt','trouser'))
    broad={'anwar':18,'karim':14,'mahbub':4,'rakib':-4}[kind]
    face={'anwar':'M73 50 Q76 12 124 13 Q170 14 173 51 L170 91 Q165 121 124 128 Q83 122 76 93Z',
          'karim':'M72 54 Q73 18 121 19 Q169 19 172 54 L170 92 Q165 120 124 126 Q82 121 76 94Z',
          'mahbub':'M76 52 Q77 14 122 13 Q166 15 170 50 L167 92 Q161 119 123 127 Q84 119 78 92Z',
          'rakib':'M79 50 Q78 15 122 13 Q164 14 167 49 L164 91 Q158 119 123 126 Q88 119 81 93Z'}[kind]
    hairpath={'anwar':'M74 57 Q67 19 95 12 Q135 -3 159 16 Q175 26 173 55 Q147 39 128 40 Q101 34 74 57Z',
       'karim':'M74 56 Q70 21 92 17 Q113 7 131 19 Q156 12 169 33 L172 57 Q156 39 139 40 Q114 27 97 42Z',
       'mahbub':'M76 57 Q70 22 94 15 Q125 1 150 15 Q172 21 170 53 Q146 41 129 36 Q102 48 76 57Z',
       'rakib':'M78 54 Q71 19 98 12 Q133 0 156 17 Q170 25 167 53 Q139 36 124 36 Q98 46 78 54Z'}[kind]
    glasses=('<g fill="none" stroke="%s" stroke-width="4"><rect x="84" y="66" width="31" height="23" rx="8"/><rect x="130" y="66" width="31" height="23" rx="8"/><path d="M115 75 Q122 72 130 75"/></g>'%ink) if spec['glasses'] else ''
    moustache=(f'<path d="M102 102 Q111 95 123 102 Q134 95 145 102 Q134 109 123 105 Q112 109 102 102Z" fill="{ink}"/>' if spec['mustache'] else '')
    wrinkles=(f'<path d="M87 95 q7 3 12 2 M148 97 q7 1 12 -3 M108 54 q16 -3 30 0" fill="none" stroke="#9B735E" stroke-width="2"/>' if spec['old'] else '')
    return f'''<g stroke="{ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M102 111 L103 145 Q122 157 143 144 L142 111Z" fill="{skin}"/>
      <path d="M{74-broad} 151 Q87 138 106 140 L142 140 Q162 139 {176+broad} 153 L{185+broad} 269 Q155 279 122 278 Q91 279 {62-broad} 269Z" fill="{shirt}"/>
      <path d="M103 141 L122 164 L143 141 M122 165 V223" fill="none" stroke="#50645F" stroke-width="3"/>
      <path d="M{72-broad} 158 Q{58-broad} 165 {53-broad} 185 L{41-broad} 245 Q{38-broad} 257 {48-broad} 261 Q{56-broad} 263 {61-broad} 249 L{78-broad} 200 M{176+broad} 158 Q{190+broad} 165 {195+broad} 185 L{206+broad} 245 Q{209+broad} 257 {199+broad} 261 Q{191+broad} 263 {186+broad} 249 L{169+broad} 200" fill="{skin}"/>
      <path d="M{70-broad} 159 Q{60-broad} 160 {56-broad} 181 L{52-broad} 198 L{75-broad} 205 L84 172 M{177+broad} 157 Q{190+broad} 164 {195+broad} 185 L{197+broad} 198 L{177+broad} 206 L165 172" fill="{shirt}"/>
      <path d="M75 271 L77 373 Q95 384 116 376 L122 294 L132 376 Q151 382 171 373 L171 270" fill="{trous}"/>
      <path d="M85 374 L85 400 Q97 410 113 402 L113 377 M140 377 L140 402 Q154 409 169 401 L168 374" fill="{skin}"/>
      <path d="M81 402 Q97 398 114 402 L116 412 Q100 417 78 414Z M139 403 Q154 399 169 402 Q182 406 181 414 Q159 417 138 414Z" fill="{ink}" stroke="none"/>
      <path d="{face}" fill="{skin}"/><path d="{hairpath}" fill="{hair}"/>
      <path d="M88 64 Q98 59 109 63 M136 63 Q146 59 157 64" fill="none" stroke-width="3"/>
      <ellipse cx="99" cy="76" rx="9" ry="5" fill="#F0E4D2" stroke-width="2"/><ellipse cx="146" cy="76" rx="9" ry="5" fill="#F0E4D2" stroke-width="2"/>
      <circle cx="100" cy="76" r="3" fill="{ink}" stroke="none"/><circle cx="145" cy="76" r="3" fill="{ink}" stroke="none"/>
      <path d="M123 77 Q118 91 125 94 L130 93" fill="none" stroke="#966A54" stroke-width="3"/>
      <path d="M111 108 Q124 114 138 108" fill="none" stroke-width="3"/>{moustache}{wrinkles}{glasses}
    </g>'''

def child():
 return f'''<g stroke="{ink}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
 <ellipse cx="112" cy="93" rx="67" ry="69" fill="#31403C"/><path d="M69 64 Q69 20 111 19 Q158 19 157 65 L153 96 Q145 125 112 129 Q80 125 72 97Z" fill="#C28C69"/>
 <path d="M70 61 Q65 23 92 17 Q130 6 152 31 L155 55 Q132 39 108 39 Q90 52 70 61Z" fill="#31403C"/>
 <path d="M67 150 Q80 138 94 136 H130 Q146 139 158 151 L179 275 Q143 291 111 290 Q72 290 42 275Z" fill="#D6B65F"/>
 <path d="M68 163 Q52 170 46 190 L38 221 Q35 233 44 235 Q52 237 57 227 L72 200 M155 163 Q169 169 175 188 L184 220 Q186 231 178 235 Q170 236 165 225 L151 201" fill="#C28C69"/>
 <path d="M79 284 L79 330 Q90 335 99 330 L99 287 M127 286 L127 330 Q137 335 147 329 L146 282" fill="#C28C69"/>
 <path d="M77 328 Q86 325 100 328 L103 340 Q87 343 72 340Z M126 329 Q138 325 148 329 L157 337 Q153 342 126 341Z" fill="{ink}" stroke="none"/>
 <path d="M83 68 Q92 63 100 68 M124 68 Q133 63 142 68" fill="none" stroke-width="3"/>
 <ellipse cx="93" cy="80" rx="9" ry="6" fill="#F0E4D2" stroke-width="2"/><ellipse cx="132" cy="80" rx="9" ry="6" fill="#F0E4D2" stroke-width="2"/><circle cx="94" cy="80" r="3" fill="{ink}" stroke="none"/><circle cx="132" cy="80" r="3" fill="{ink}" stroke="none"/>
 <path d="M105 101 Q113 107 124 101" fill="none" stroke-width="3"/><path d="M144 44 l13 -6" stroke="#B95F49" stroke-width="8"/>
 </g>'''

def shiuli():
 # A distinct center part, tied-back hair and terracotta sari for the comparison pass.
 s=person('amena').replace('#73907B','#A86959').replace('#617D70','#A86959').replace('#D0C5A3','#D7C6AA').replace('#59615B','#303D3B').replace('#B98667','#BE896A')
 # Remove elder facial creases and introduce a separate long-braid silhouette.
 s=s.replace('<path d="M86 83 q8 -4 15 0 M140 83 q8 -4 15 0 M89 101 q7 4 13 3 M140 104 q8 1 14 -4" stroke="#9D6F59" stroke-width="2" fill="none"/>','')
 braid=f'<path d="M162 91 Q182 105 186 137 L191 184 Q194 205 184 214 Q169 211 167 195 L165 145 Q163 120 152 111Z" fill="#303D3B" stroke="{ink}" stroke-width="5"/><path d="M172 127 l12 6 M173 143 l13 7 M175 159 l12 7 M177 176 l11 6" fill="none" stroke="#5B6A62" stroke-width="3"/>'
 return braid+s

cast=[('Mitu','Guarded / attentive',person('mitu'),1.02),('Amena','Grounded / warm',person('amena'),.95),
 ('Anwar','Broad / quietly kind',man('anwar'),1.04),('Karim','Softer stance / glasses',man('karim'),.96),
 ('Rakib','Adult / hurried',man('rakib'),1.00),('Mahbub','Open / composed',man('mahbub'),1.02),
 ('Shiuli','Reserved / empathetic',shiuli(),.99),('Piu','Curious / observant',child(),.95)]
parts=[]
for i,(name,caption,art,scale) in enumerate(cast):
 row,col=divmod(i,4);x=50+col*425;y=140+row*500
 native_height=340 if name=='Piu' else 414
 # Baselines are not a relationship scale chart: Piu is displayed within her own card.
 parts.append(f'<g transform="translate({x} {y})"><rect width="400" height="460" rx="18" fill="#F5EBDD"/><path d="M25 389 H375" stroke="#C9BBA3" stroke-width="3"/><ellipse cx="180" cy="390" rx="80" ry="10" fill="#D7CBB5"/><g transform="translate(57 {390-native_height*scale:.1f}) scale({scale})">{art}</g><text x="26" y="426" fill="{ink}" font-family="Georgia,serif" font-size="25">{name}</text><text x="175" y="426" fill="#648079" font-family="sans-serif" font-size="14">{caption}</text></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1800 1190" width="1800" height="1190">
<rect width="1800" height="1190" fill="#EDE1CA"/><text x="55" y="60" fill="{ink}" font-family="Georgia,serif" font-size="38">Cast exploration · first pass</text><text x="58" y="95" fill="#648079" font-family="sans-serif" font-size="19">Original SVG / distinct silhouettes under review / not approved characters or rigs</text>{''.join(parts)}
<text x="55" y="1170" fill="#648079" font-family="sans-serif" font-size="17">Separate card scales · child/younger versions, turnarounds, expression and gesture sheets remain incomplete.</text></svg>'''
Path('approvals/character_designs/early_cast_lineup.svg').write_text(svg,encoding='utf8')
print('First-pass, unapproved lineup generated')
