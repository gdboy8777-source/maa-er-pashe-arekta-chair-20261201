"""Sequence 07: a repaired frame, repaired pallu, and the second chair, not a replacement."""
import sys,math
import film_late_stage as L
T,A,M,E=L.T,L.A,L.M,L.E;R=T.ROOT;SEQUENCE='07';FRAMES=(20470,22748);OUTPUT_NAME='Sequence_07_852_to_947s_1080p.mp4'
O=R/'production/full_film_v1/sequence_07';O.mkdir(parents=True,exist_ok=True)
SHOTS=[(20470/24,858,'E21','market-together'),(858,863,'E22','new-frame'),(863,871.7,'E21','beautiful-father'),(871.7,878,'E21','frame-will-last'),(878,883,'E24','photo-hung'),(883,894,'E24','missed-wedding-apology'),(894,901,'E24','cheek-and-forgiveness'),(901,906,'E24','pallu-correction'),(906,912,'E24','hand-and-tea'),(912,918,'E24','not-fathers-cup'),(918,924,'E24','blue-cup-handoff'),(924,932,'E24','tea-and-portrait'),(932,939,'E23','evening-household'),(939,22748/24,'E24','second-chair')]
BG={};CHECKS=[]
def prepare():
 global BG
 # The final blue cup is animated from the real tea table, never duplicated on it.
 BG=L.backgrounds(SHOTS,{'E24':['final-tea-table']})
def render(t,save=False):
 a,b,code,act=next(s for s in SHOTS if s[0]<=t<s[1]);u=t-a;dur=b-a
 st=L.Stage(t,BG[code],[[1205,333,1371,558]] if code=='E24' and act!='photo-hung' else [])
 if act=='market-together':
  st.walk('mitu',660,1040,u,dur,k=1.02,em='touched');st.walk('amena',1000,1340,u,dur,k=.99,em='affection')
 elif act=='new-frame':
  cx,cy=1120,810
  mp=st.reach('mitu',870,1000,1.05,[(1,cx-57,cy+21)]);ap=st.reach('amena',1425,1000,1.05,[(0,cx+104,cy+22)])
  st.actor('mitu',870,1000,1.05,mp,'thinking',look=2,nod=3);st.actor('amena',1425,1000,1.05,ap,'touched',look=-2,nod=3)
  # Frame-shop insert: same locked Anwar portrait and new wood frame.
  st.f+=E.photo(cx-58,cy-126,166,214,True)
 elif act in ['beautiful-father','frame-will-last']:
  cx,cy=1130,802
  ap=st.reach('amena',1350,1000,1.04,[(0,cx+86,cy+24),(1,cx+37,cy-35)])
  mp=st.reach('mitu',870,1000,1.05,[(1,cx-49,cy+24)],A.POSES['heart'])
  st.actor('mitu',870,1000,1.05,mp,'touched',look=2,nod=3)
  st.actor('amena',1350,1000,1.04,ap,'affection',look=-2,nod=4)
  st.f+=E.photo(cx-50,cy-124,150,208,True)
 elif act=='photo-hung':
  # A purposeful cut finds the picture already on its original hook. No floating frame tween.
  q=A.ramp(u,.4,3.6);po=st.reach('mitu',1120,1000,1.06,[(1,1203,563)])
  st.actor('mitu',1120,1000,1.06,A.blendpose(po,A.POSES['rest'],q),'touched',look=2,nod=-4)
  st.actor('amena',790,1000,1.04,A.POSES['heart'],'affection',blue=True,look=2,nod=3)
 elif act in ['missed-wedding-apology','cheek-and-forgiveness','pallu-correction','hand-and-tea','not-fathers-cup']:
  dx,dg,dk=760,1000,1.08;mx,mg,mk=1035,1000,1.04
  dp=A.POSES['heart'];ap=A.POSES['rest'];de='guilty';ae='affection'
  if act=='missed-wedding-apology':dp=A.posekeys(u,[(0,'rest'),(1.5,'heart'),(4.5,'open'),(7,'heart'),(dur,'heart')])
  elif act=='cheek-and-forgiveness':
   # Mother reaches daughter's near cheek, with anticipation and a slow release.
   ap=st.reach('amena',mx,mg,mk,[(0,843,640)])
   ap=A.blendpose(A.POSES['rest'],ap,A.pulse(u,.4,2.2,6.8));de='held_tears'
  elif act=='pallu-correction':
   # Both wrists grip two points on the same short cloth panel; no moving texture.
   q=A.ramp(u,.3,3.8);h1=(A.mix(985,1005,q),A.mix(738,718,q));h2=(A.mix(970,995,q),A.mix(785,765,q))
   dp=st.reach('mitu',dx,dg,dk,[(0,*h1),(1,*h2)]);de='touched'
   st.actor('amena',mx,mg,mk,ap,ae,blue=True,look=-2,nod=4)
   st.f+=E.path(f'M{h1[0]} {h1[1]}Q1030 741 1052 788L1024 809Q1006 785 {h2[0]} {h2[1]}Z','#527f9b')+E.path(f'M{h1[0]} {h1[1]}Q1020 750 {h2[0]} {h2[1]}','none','#eee2c7',5)
  elif act=='hand-and-tea':
   dp=st.reach('mitu',dx,dg,dk,[(1,907,794)]);ap=st.reach('amena',mx,mg,mk,[(0,916,797)]);de='touched'
  else:
   wipe=st.reach('mitu',dx,dg,dk,[(0,703,641)],A.POSES['heart']);dp=A.blendpose(A.POSES['heart'],wipe,A.pulse(u,.2,1,2.5));de='touched';ae='laugh'
  if act!='pallu-correction':st.actor('amena',mx,mg,mk,ap,ae,blue=True,look=-2,nod=4)
  st.actor('mitu',dx,dg,dk,dp,de,look=2,nod=4)
  st.f+=E.table(1210,1054,290,135,'#a27645')+E.cup(1150,916,.85,blue=True)+E.kettle(1260,917,.75)
 elif act=='blue-cup-handoff':
  q=A.ramp(u,.5,4.7);cx=A.mix(1150,960,q);cy=A.mix(916,835,q)
  dp=st.reach('mitu',760,1000,1.08,[(1,cx-14,cy-10)])
  ap=st.reach('amena',1085,1000,1.04,[(0,cx+18,cy-9)])
  st.actor('mitu',760,1000,1.08,dp,'touched',look=2,nod=3)
  st.actor('amena',1085,1000,1.04,ap,'laugh',blue=True,look=-2,nod=3)
  st.f+=E.table(1210,1054,290,135,'#a27645')+E.kettle(1260,917,.75)+E.cup(cx,cy,.85,blue=True);st.steam(cx,cy)
 elif act=='evening-household':
  st.actor('amena',880,1000,1.04,A.POSES['open'],'affection',blue=True,look=2,nod=3)
  st.actor('karim',1510,1000,1.04,A.POSES['heart'],'affection',look=-2,nod=3)
  dp=st.reach('mitu',600,1000,1.02,[(1,675,833)]);st.actor('mitu',600,1000,1.02,dp,'touched',look=2,nod=2)
  st.f+=E.cup(688,842,.85,blue=True);st.steam(688,842)
 else:
  # Final ordinary second chair belongs beside Amena, not underneath or instead of the portrait.
  # Amena sits on the set's original chair (966); Karim's different chair is integrated on the right.
  st.f+=L.V.chair(1540,985,.90)+E.table(1210,1054,290,135,'#a27645')+E.kettle(1260,917,.75)
  st.actor('amena',966,1045,1.04,A.POSES['rest'],'affection',blue=True,seated=True,look=2,nod=3)
  st.actor('karim',1540,1055,1.04,A.POSES['rest'],'affection',seated=True,look=-2,nod=3)
  cx,cy=718,828;dp=st.reach('mitu',650,1000,1.04,[(1,cx-13,cy-9)],A.POSES['heart'])
  st.actor('mitu',650,1000,1.04,dp,'touched',look=2,nod=-2)
  st.f+=E.cup(cx,cy,.85,blue=True);st.steam(cx,cy)
  # Same image through the narration tail; no slogan, title slate, fade-out or obscuring credits.
  st.camera=(960,540,1.035-.035*A.ramp(u,0,dur)) if act=='second-chair' else (960,540,1)
 return st.finish(CHECKS,act,O/'source_frames'/f'{t:08.3f}.svg' if save else None)
if __name__=='__main__':L.main(sys.modules[__name__])
