"""Sequence 06: the doll, ordinary teasing, and room for Anwar's memory."""
import sys,math
import film_late_stage as L
T,A,M,E=L.T,L.A,L.M,L.E;R=T.ROOT;SEQUENCE='06';FRAMES=(17357,20470);OUTPUT_NAME='Sequence_06_723_to_852s_1080p.mp4'
O=R/'production/full_film_v1/sequence_06';O.mkdir(parents=True,exist_ok=True)
SHOTS=[(17357/24,728.3,'E23','karim-returns-doll'),(728.3,732,'E23','bag-down-doll-gift'),(732,739,'E27','forgotten-chilies'),(739,747.5,'E27','karim-forgot'),(747.5,752,'E27','amena-teases'),(752,761.5,'E23','old-rhythm-new-companion'),(761.5,770.5,'E20','anniversary-flowers'),(770.5,777,'E03','karim-in-courtyard'),(777,784.3,'E03','private-time'),(784.3,789,'E03','respectful-departure'),(789,793,'E20','daughter-sits-beside'),(793,807.5,'E20','sweet-tea-memory'),(807.5,814,'E20','tears-and-small-smile'),(814,821,'E20','food-arrives'),(821,835,'E20','eat-and-milad'),(835,844,'E20','memory-with-company'),(844,20470/24,'E20','understanding')]
BG={};CHECKS=[]
def prepare():
 global BG
 BG=L.backgrounds(SHOTS)
def render(t,save=False):
 a,b,code,act=next(s for s in SHOTS if s[0]<=t<s[1]);u=t-a;dur=b-a;st=L.Stage(t,BG[code],[[1138,310,1275,442]] if code in ['E23','E27'] else ([[1205,333,1371,558]] if code=='E20' else []))
 if act=='karim-returns-doll':
  root=lambda z:A.mix(1700,1400,A.ramp(z,.35,dur-.35));x=root(u);g,k=1000,1.05
  po=st.reach('karim',x,g,k,[(0,x-80,817),(1,x+65,841)])
  st.actor('karim',x,g,k,po,'affection',feet=A.footcycle('karim',u,root,k,(.35,dur-.35)),look=-2)
  st.f+=L.doll(x-80,850,.8)+L.bag(x+65,883,.72)
  st.actor('piu',1100,1000,1.00,A.POSES['open'],'happy',look=2)
 elif act=='bag-down-doll-gift':
  q=A.ramp(u,.3,2.8);hx=A.mix(1320,1210,q);hy=A.mix(817,873,q)
  kp=st.reach('karim',1400,1000,1.05,[(0,hx,hy),(1,1465,A.mix(841,951,q))]);pp=st.reach('piu',1100,1000,1.00,[(1,hx+12,hy+3)])
  st.actor('karim',1400,1000,1.05,kp,'affection',look=-2,nod=3)
  st.actor('piu',1100,1000,1.00,A.blendpose(A.POSES['open'],pp,q),'joy',look=2,nod=-3)
  st.f+=L.doll(hx,hy+32,.8)+L.bag(1465,A.mix(883,993,q),.72)
 elif act in ['forgotten-chilies','karim-forgot','amena-teases','old-rhythm-new-companion']:
  if act=='karim-forgot':
   touch=st.reach('karim',1390,1000,1.05,[(1,1440,529)])
   kp=A.blendpose(A.POSES['rest'],touch,A.pulse(u,.3,1.5,3.8));ke='embarrassed'
  else:kp=A.POSES['open'] if act=='old-rhythm-new-companion' else A.POSES['rest'];ke='shy'
  ap=A.posekeys(u,[(0,'rest'),(.7,'open'),(2.3,'point'),(4,'rest'),(dur,'rest')])
  st.actor('amena',860,1000,1.05,ap,'mock_anger' if act!='old-rhythm-new-companion' else 'laugh',look=2,nod=2)
  st.actor('karim',1390,1000,1.05,kp,ke,look=-2,nod=3)
  st.actor('mitu',570,1000,1.02,A.POSES['heart'],'laugh' if act=='old-rhythm-new-companion' else 'touched',look=2,nod=2)
  pp=st.reach('piu',1680,1000,.96,[(0,1630,880),(1,1642,882)]);st.actor('piu',1680,1000,.96,pp,'happy',look=-2);st.f+=L.doll(1636,910,.8)+L.bag(1465,993,.72)
 elif act=='anniversary-flowers':
  st.actor('mitu',775,1000,1.07,A.POSES['heart'],'sad',look=2,nod=5)
  st.camera=(1040,540,1.005+.035*A.ramp(u,0,dur))
 elif code=='E03':
  if act=='respectful-departure':st.walk('karim',1160,1630,u,dur,g=1000,k=1.05,em='affection')
  else:
   kp=A.posekeys(u,[(0,'rest'),(1,'open'),(3.2,'heart'),(5,'open'),(dur,'rest')])
   st.actor('karim',1160,1000,1.05,kp,'affection',look=-2,nod=3)
  st.actor('mitu',810,1000,1.08,A.POSES['rest'],'touched',look=2,nod=4)
 else:
  # The wall portrait and memorial flowers remain visible; portrait never gets a mouth pose.
  if act=='daughter-sits-beside':
   # Match-cut into settled seated pose; no fake sliding from standing into a chair.
   mp=A.POSES['heart'];ap=A.POSES['rest'];ae='sad'
  elif act=='sweet-tea-memory':
   ap=A.posekeys(u,[(0,'rest'),(2,'open'),(4.7,'heart'),(8,'open'),(11,'heart'),(dur,'rest')]);mp=A.POSES['heart'];ae='held_tears'
  elif act=='tears-and-small-smile':
   touch=st.reach('amena',966,1045,1.04,[(0,913,641)]);ap=A.blendpose(A.POSES['heart'],touch,A.pulse(u,.4,1.5,3.6));mp=A.POSES['heart'];ae='touched'
  else:ap=A.POSES['rest'];mp=A.POSES['heart'];ae='touched'
  st.actor('mitu',560,1055,1.04,mp,'touched',seated=True,look=2,nod=5)
  st.actor('amena',966,1045,1.04,ap,ae,seated=True,look=2 if act in ['food-arrives','eat-and-milad'] else -2,nod=4)
  if act in ['food-arrives','eat-and-milad','memory-with-company','understanding']:
   x=1600 if act=='food-arrives' else 1510;q=A.ramp(u,.4,4.9) if act=='food-arrives' else 1
   hx=A.mix(1515,1320,q);hy=A.mix(803,716,q)
   kp=st.reach('karim',x,1000,1.05,[(0,hx,hy)]) if act=='food-arrives' else A.posekeys(u,[(0,'rest'),(1.5,'open'),(4,'heart'),(7,'open'),(10,'heart'),(dur,'rest')])
   st.actor('karim',x,1000,1.05,kp,'affection',look=-2,nod=3)
   st.f+=L.food(hx,hy+14,.9) if act=='food-arrives' else L.food(1320,730,.9)
  # No new visual re-enactment of Anwar saying the embedded quote: Amena owns D045 throughout.
 return st.finish(CHECKS,act,O/'source_frames'/f'{t:08.3f}.svg' if save else None)
if __name__=='__main__':L.main(sys.modules[__name__])
