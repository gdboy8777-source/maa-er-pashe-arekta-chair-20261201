"""Sequence 05: the missed wedding, Piu's question, returning to an unchanged memory."""
import sys,math
import film_late_stage as L
T,A,M,E=L.T,L.A,L.M,L.E;R=T.ROOT;SEQUENCE='05';FRAMES=(13634,17357);OUTPUT_NAME='Sequence_05_568_to_723s_1080p.mp4'
O=R/'production/full_film_v1/sequence_05';O.mkdir(parents=True,exist_ok=True)
SHOTS=[(13634/24,574,'E14','night-before'),(574,589,'E14','blue-sari-request'),(589,596,'E11','daughter-hesitates'),(596,607,'E18','father-photo-refusal'),(607,613,'E12','brother-absent'),(613,623.5,'E17','wedding-photograph'),(623.5,629.5,'E27','karim-moves-in'),(629.5,636.5,'E10','days-without-call'),(636.5,643.1,'E10','piu-question'),(643.1,648.5,'E10','new-household-answer'),(648.5,657,'E10','piu-still-my-nanu'),(657,665.5,'E10','decision'),(665.5,672,'E03','return-together'),(672,680,'E27','same-photo-two-cups'),(680,687,'E27','welcome-piu'),(687,696,'E27','old-cup-question'),(696,703,'E27','old-cup-stays'),(703,716.5,'E27','new-blue-cup-joke'),(716.5,17357/24,'E27','laughter-returns')]
BG={};CHECKS=[]
def prepare():
 global BG
 BG=L.backgrounds(SHOTS)
def render(t,save=False):
 a,b,code,act=next(s for s in SHOTS if s[0]<=t<s[1]);u=t-a;dur=b-a
 st=L.Stage(t,BG[code],[[1138,310,1275,442]] if code in ['E27','E17','E14'] else [])
 if act in ['night-before','blue-sari-request']:
  st.phone('amena',860,1000,1.08,'affection',po=A.posekeys(u,[(0,'rest'),(3,'heart'),(7,'open'),(dur,'heart')]),look=2,nod=4)
  # Sari laid on a real table; same blue as the wedding and final pallu.
  st.f+=E.path('M1110 850Q1190 822 1270 850L1260 912Q1185 940 1103 904Z','#527f9b')+E.path('M1115 891Q1190 920 1260 895','none','#eee2c7',7)
 elif act=='daughter-hesitates':
  st.phone('mitu',900,1000,1.12,'guilty',po=A.POSES['heart'],look=-2,nod=6)
 elif act=='father-photo-refusal':
  st.actor('mitu',824,1000,1.1,A.posekeys(u,[(0,'heart'),(3,'cross'),(6,'heart'),(dur,'rest')]),'hurt',look=2,nod=7)
 elif act=='brother-absent':
  st.phone('rakib',1060,1000,1.1,'guilty',look=-2,nod=6)
 elif act=='wedding-photograph':
  # A remembered photograph, not a fabricated wedding ritual or additional guests.
  st.actor('amena',775,1055,1.04,A.POSES['rest'],'sad',seated=True,blue=True,look=-1,nod=3)
  st.actor('karim',1112,1055,1.04,A.POSES['rest'],'shy',seated=True,look=-1,nod=2)
  st.camera=(960,540,1.005+.025*A.ramp(u,0,dur))
 elif act=='karim-moves-in':
  x=st.walk('karim',1660,1390,u,dur,g=1000,k=1.05,em='shy');st.f+=L.bag(x-75,851,.72)
  st.actor('amena',870,1000,1.05,A.POSES['open'],'affection',look=2)
 elif act=='days-without-call':
  st.actor('mitu',830,1000,1.1,A.POSES['cross'],'guilty',look=-2,nod=6)
  st.f+=T.phone(1130,817,.9)
 elif act in ['piu-question','new-household-answer','piu-still-my-nanu','decision']:
  pp=A.posekeys(u,[(0,'rest'),(.7,'open'),(2,'heart'),(4,'open'),(dur,'rest')]);mp=A.POSES['rest']
  if act=='new-household-answer':mp=A.posekeys(u,[(0,'rest'),(.5,'open'),(2,'rest'),(dur,'rest')])
  if act=='decision':
   # The decision is a visible softened posture and offered hand, not another talking mouth.
   q=A.ramp(u,.7,3.6);hx,hy=1020,881
   mp=st.reach('mitu',875,1000,1.1,[(1,hx,hy)],A.POSES['heart']);mp=A.blendpose(A.POSES['cross'],mp,q)
   pp=st.reach('piu',1130,1000,1.05,[(0,hx+10,hy+2)]);pp=A.blendpose(A.POSES['rest'],pp,q)
  st.actor('mitu',875,1000,1.1,mp,'touched' if act=='decision' else 'guilty',look=2,nod=5)
  st.actor('piu',1130,1000,1.05,pp,'worried' if act!='decision' else 'affection',look=-2,nod=-3)
 elif act=='return-together':
  st.walk('mitu',460,780,u,dur,k=1.02,em='worried');st.walk('piu',720,1010,u,dur,k=.99,em='happy')
 elif act=='same-photo-two-cups':
  # Same veranda anchors; neither a transfer of the old cup nor a discarded photo is invented.
  st.actor('mitu',820,1000,1.05,A.POSES['rest'],'surprise',look=2,nod=-2)
  st.actor('piu',1560,1000,1.00,A.POSES['rest'],'happy',look=-2)
  st.camera=(1045,540,1.015+.025*A.ramp(u,0,dur))
 elif act=='welcome-piu':
  # Kneeling-height embrace: two independent wrist targets, child feet remain on the floor.
  q=A.ramp(u,.5,2.3)
  ap=st.reach('amena',965,1077,1.08,[(1,1128,854),(0,1075,884)])
  pp=st.reach('piu',1130,1000,1.00,[(0,1027,859),(1,1034,872)])
  st.actor('amena',965,1077,1.08,A.blendpose(A.POSES['open'],ap,q),'affection',blue=False,look=2,nod=3)
  st.actor('piu',1130,1000,1.00,A.blendpose(A.POSES['rest'],pp,q),'joy',look=-2,nod=-3)
  st.actor('mitu',705,1000,1.06,A.POSES['heart'],'touched',look=2,nod=4)
 else:
  mx,mg,mk=820,1000,1.06;dx,dg,dk=1255,1055,1.10;cx,cy=1198,835
  dp=st.reach('mitu',dx,dg,dk,[(0,cx-12,cy-9)])
  if act=='old-cup-question':dp=st.reach('mitu',dx,dg,dk,[(0,cx-12,cy-9)],A.POSES['open'])
  ap=A.posekeys(u,[(0,'rest'),(1.8,'open'),(4.2,'heart'),(7,'open'),(dur,'rest')])
  st.actor('amena',mx,mg,mk,ap,'affection' if act!='new-blue-cup-joke' else 'shy',look=2,nod=2)
  st.actor('mitu',dx,dg,dk,dp,'laugh' if act=='laughter-returns' else 'touched',seated=True,look=-2,nod=2)
  st.f+=E.cup(cx,cy,.86);st.steam(cx,cy)
  st.actor('piu',1595,1000,1.00,A.POSES['rest'],'happy',look=-2)
 return st.finish(CHECKS,act,O/'source_frames'/f'{t:08.3f}.svg' if save else None)
if __name__=='__main__':L.main(sys.modules[__name__])
