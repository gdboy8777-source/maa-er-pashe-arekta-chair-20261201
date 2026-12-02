"""Apply approved full-film dialogue/FX runtime to the praised first 120s acting pass.
Original V4 staging retained, with actual camera-aware bubble placement.
"""
import sys,math,inspect,argparse
from pathlib import Path
import film_dialogue_runtime as F
import film_sequence_io as IO
T,A,M,E=F.T,F.A,F.M,F.E;R=T.ROOT;SEQUENCE='01';FRAMES=(0,2880);OUTPUT_NAME='Sequence_01_0_to_120s_1080p.mp4';O=R/'production/full_film_v1/sequence_01';O.mkdir(exist_ok=True,parents=True)
for d in ['stills','source_frames']:(O/d).mkdir(exist_ok=True)
SHOTS=T.SHOTS;CHECKS=[];STATE={'cast':[],'camera':(960,540,1),'bg':'','t':0,'svg_calls':0,'svg':''}
def acting(n,t,x,g=995,k=1.23,po=None,emotion='neutral',**kwargs):
 s,m=F.render_actor(n,t,x,g,k,po,emotion_name=emotion,**kwargs);STATE['cast'].append(m);return s
T.actor=acting;oldsvg=T.svg_layer

def layer(f):
 STATE['svg_calls']+=1
 if STATE['svg_calls']!=1:return oldsvg(f)
 t=STATE['t'];cast=STATE['cast'];bg=STATE['bg'];fx=''
 if bg in ['kitchen','veranda']:
  for j in range(10):
   xx=(1280 if bg=='kitchen' else 310)+(j*79%420)+10*math.sin(t*.24+j);yy=555+((j*71+t*(7+j%3))%365)
   fx+=f'<circle cx="{xx}" cy="{yy}" r="1.6" fill="#ffe9b9" opacity=".21" stroke="none"/>'
 if bg=='veranda':
  for j in range(3):
   rise=(t*.27+j*.33)%1;xx=900+15*math.sin(t*.9+j);yy=785-66*rise
   fx+=f'<path d="M{xx} {yy}q-13-14 0-28t0-25" fill="none" stroke="#f7e8cf" stroke-width="3.2" stroke-opacity="{.22*math.sin(math.pi*rise)}"/>'
 extra=[[1138,310,1275,442]] if bg=='veranda' else []
 bub,check=F.bubble(t,cast,STATE['camera'],extra)
 if check:CHECKS.append(dict(time=round(t,4),**check));assert check['speaker_visible'],check
 svg=oldsvg(fx+f+bub);STATE['svg']=svg;return svg
T.svg_layer=layer;T.__dict__['_film_state']=STATE
source=inspect.getsource(T.scene).replace('camera=(1095,635,1.35+.035*ramp(u,0,dur))','camera=(1095,635,1.20)').replace('camera=(1285,645,1.40+.045*ramp(u,0,dur))','camera=(1285,645,1.23)')
needle=" layer=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg_layer(f).encode()))).convert('RGBA');im.paste(layer,(0,0),layer)"
assert needle in source
source=source.replace(needle," _film_state.update(camera=camera,bg=bgname)\n"+needle)
exec(source,T.__dict__)
def prepare():T.prepare()
def render(t,save=False):
 STATE.update(cast=[],camera=(960,540,1),bg='',t=t,svg_calls=0,svg='');im,_,idx=T.scene(t)
 if save:(O/'source_frames'/f'{t:08.3f}.svg').write_text(STATE['svg'])
 return im,SHOTS[idx][3]
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--render',action='store_true');args=p.parse_args();prepare();IO.movie(sys.modules[__name__]) if args.render else IO.stills(sys.modules[__name__])
