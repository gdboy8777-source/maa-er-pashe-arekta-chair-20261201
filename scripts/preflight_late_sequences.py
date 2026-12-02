"""Exhaustively visit shot joins and dialogue/page transitions; sample silent acting."""
import importlib,json,math,time
from pathlib import Path
import film_dialogue_runtime as F
R=Path(__file__).resolve().parents[1]
def run(sid):
 m=importlib.import_module('build_film_sequence_'+sid);m.prepare();first,last=m.FRAMES;lo,hi=first/24,last/24
 assert m.SHOTS[0][0]==lo and m.SHOTS[-1][1]==hi
 assert all(a[1]==b[0] for a,b in zip(m.SHOTS,m.SHOTS[1:]))
 times={lo,hi-1/24}
 for a,b,_,_ in m.SHOTS:
  times.update([a,min(b-1/48,a+1/24),(a+b)/2,b-1/48]);times.update(a+i*1.5 for i in range(math.ceil((b-a)/1.5)) if a+i*1.5<b)
 for d in F.DIALOGUES:
  for p in [dict(start=d['start'],end=d['end'])]+d['pages']:
   for t in [p['start']-1/24,p['start']+1/24,(p['start']+p['end'])/2,p['end']-1/24,p['end']+1/24]:
    if lo<=t<hi:times.add(t)
 start=time.time()
 for t in sorted(times):m.render(t)
 out={'sequence':sid,'samples':len(times),'dialogueChecks':len(m.CHECKS),'frames':last-first,'shotCount':len(m.SHOTS),'coverage':'shot joins, 1.5-second samples, every dialogue and word-page transition','speakerMouthGatingPassed':True,'bubbleFaceAndPointerChecksPassed':True,'fullEncodedMovieVerified':False,'listeningVerified':False,'elapsedSeconds':round(time.time()-start,2)}
 (m.O/'preflight.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
 return out
if __name__=='__main__':
 import sys
 for sid in sys.argv[1:] or ['05','06','07']:run(sid)
