"""Recover a finalized, decodable silent prefix after a renderer process was killed.
Retains every decoded frame, renders only the missing tail, then muxes source narration.
Requires post-recovery technical AND artistic review; not a final-delivery shortcut.
"""
import argparse,importlib,subprocess,json,shutil,hashlib
from pathlib import Path
import build_narration_test_v1 as T
import imageio_ffmpeg
P={'02':(2880,6048,'Sequence_02_120_to_252s_1080p.mp4'),'03':(6048,10331,'Sequence_03_252_to_430s_1080p.mp4')}
def recover(part):
 m=importlib.import_module('build_film_sequence_'+part);first,last,name=P[part];expected=last-first;O=m.O;silent=O/f'sequence_{part}_silent.mp4'
 assert not (O/name).exists(),'Final mux already exists; verify it rather than overwriting it.'
 n,sec=imageio_ffmpeg.count_frames_and_secs(str(silent));assert 0<n<=expected,(n,expected)
 prefix=O/f'sequence_{part}_interrupted_prefix.mp4';assert not prefix.exists(),'Recovery prefix already exists; inspect existing recovery first.';shutil.copyfile(silent,prefix)
 if n<expected:
  m.prepare();tail=O/f'sequence_{part}_recovery_tail.mp4';log=open(O/'recovery_encode.log','w');p=subprocess.Popen([T.FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','1','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(tail)],stdin=subprocess.PIPE,stdout=log,stderr=log)
  try:
   for i in range(n,expected):im,act=m.render((first+i)/24);p.stdin.write(im.tobytes())
  finally:p.stdin.close()
  assert p.wait()==0;log.close();assert imageio_ffmpeg.count_frames_and_secs(str(tail))[0]==expected-n
  listing=O/'recovery.ffconcat';listing.write_text(f"ffconcat version 1.0\nfile '{prefix.resolve()}'\nduration {n/24:.12f}\nfile '{tail.resolve()}'\n")
  joined=O/f'sequence_{part}_recovered_silent.mp4';subprocess.run([T.FF,'-y','-f','concat','-safe','0','-i',str(listing),'-an','-c:v','copy',str(joined)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'recovery_concat.log','w'));assert imageio_ffmpeg.count_frames_and_secs(str(joined))[0]==expected
 else:joined=prefix
 final=O/name
 subprocess.run([T.FF,'-y','-i',str(joined),'-ss',str(first/24),'-i',str(T.ROOT/'inputs/narration.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t',str(expected/24),'-movflags','+faststart',str(final)],check=True,stdout=subprocess.DEVNULL,stderr=open(O/'recovery_mux.log','w'))
 receipt={'status':'internal production render recovered; verification still required','sequence':part,'prefixFramesPreserved':n,'tailFramesRendered':expected-n,'totalFrames':expected,'prefixSourceSnapshotWasNotRecorded':True,'currentTailRuntimeSha256':hashlib.sha256((T.ROOT/'scripts/film_dialogue_runtime.py').read_bytes()).hexdigest(),'sourceAudioIsContinuousOriginal':True,'finalDeliveryReady':False};(O/'recovery.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('sequence',choices=sorted(P));args=p.parse_args();recover(args.sequence)
