"""Shared production I/O: exact absolute frame intervals and original voice only."""
from pathlib import Path
import math,time,json,subprocess,hashlib
from PIL import Image,ImageDraw
import build_narration_test_v1 as T

def stills(module,times=None):
 times=times or [(a+b)/2 for a,b,_,_ in module.SHOTS]
 O=module.O;(O/'stills').mkdir(exist_ok=True);(O/'source_frames').mkdir(exist_ok=True)
 contact=Image.new('RGB',(1920,390*math.ceil(len(times)/3)),'#f1e1bf');dr=ImageDraw.Draw(contact)
 for j,t in enumerate(times):
  im,act=module.render(t,True);im.save(O/'stills'/f'{t:.3f}.jpg',quality=94);im.thumbnail((640,360));x=j%3*640;y=j//3*390;contact.paste(im,(x,y));dr.text((x+10,y+364),f'{t:.3f} / {act}',fill=T.INK)
 contact.save(O/f'Sequence_{module.SEQUENCE}_Contact_Sheet.jpg',quality=92);print('stills',len(times),'checks',len(module.CHECKS),flush=True)

def provenance():
 R=T.ROOT;paths=[R/'scripts'/n for n in ['film_dialogue_runtime.py','film_sequence_io.py','build_narration_test_v1.py','build_film_sequence_01.py','build_film_sequence_02.py','build_film_sequence_03.py','build_film_sequence_04.py','film_late_stage.py','build_film_sequence_05.py','build_film_sequence_06.py','build_film_sequence_07.py']]
 paths+=sorted((R/'approvals/environment_redesign_v3/backgrounds').glob('*.svg'))
 paths+=[R/'production/full_film_v1/dialogue_word_evidence_v2.json',R/'production/full_film_v1/full_dialogue_direction_v1.json']
 def commit(path):
  p=subprocess.run(['git','-C',str(path),'rev-parse','HEAD'],capture_output=True,text=True)
  return p.stdout.strip() if p.returncode==0 else None
 return {'filmRepositoryCommit':commit(R),'pinnedLibraryCommit':commit(R/'vendor/reference-assets'),'sourceFilesSha256':{str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths if p.exists()},'sourceNarrationSha256':hashlib.sha256((R/'inputs/narration.wav').read_bytes()).hexdigest()}

def movie(module):
 O=module.O;source=provenance();first,last=module.FRAMES;N=last-first;silent=O/f'sequence_{module.SEQUENCE}_silent.mp4';final=O/module.OUTPUT_NAME;start=time.time();log=open(O/'encode.log','w')
 p=subprocess.Popen([T.FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)],stdin=subprocess.PIPE,stdout=log,stderr=log)
 try:
  for i in range(N):
   im,act=module.render((first+i)/24);p.stdin.write(im.tobytes())
   if i%240==0:print(i,N,act,'elapsed',round(time.time()-start,1),flush=True)
 finally:p.stdin.close()
 assert p.wait()==0;log.close()
 subprocess.run([T.FF,'-y','-i',str(silent),'-ss',str(first/24),'-i',str(T.ROOT/'inputs/narration.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t',str(N/24),'-movflags','+faststart',str(final)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'mux.log','w'))
 (O/'render_checks.json').write_text(json.dumps({'scope':'internal film production sequence '+module.SEQUENCE+', not final film','absoluteFrames':[first,last],'frames':N,'sourceAudioRange':[first/24,last/24],'dialogueChecks':module.CHECKS,'listeningVerified':False,'phonemeAlignmentVerified':False,'userApprovalGateRequired':False,'sourceProvenance':source},indent=2));print('DONE',final,final.stat().st_size,flush=True)
