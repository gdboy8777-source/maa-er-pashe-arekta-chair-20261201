"""Technical verification of an actual rendered production sequence, no artistic attestation."""
from pathlib import Path
import argparse,json,hashlib,subprocess,wave
import numpy as np
import imageio_ffmpeg
R=Path(__file__).resolve().parents[1]
P={'01':(0,2880,'Sequence_01_0_to_120s_1080p.mp4'),'02':(120,3168,'Sequence_02_120_to_252s_1080p.mp4'),'03':(252,4283,'Sequence_03_252_to_430s_1080p.mp4'),'04':(10331/24,3303,'Sequence_04_430_to_568s_1080p.mp4'),'05':(13634/24,3723,'Sequence_05_568_to_723s_1080p.mp4'),'06':(17357/24,3113,'Sequence_06_723_to_852s_1080p.mp4'),'07':(20470/24,2278,'Sequence_07_852_to_947s_1080p.mp4')}
def verify(sequence, video_path=None, report_dir=None):
 start,count,name=P[sequence];O=Path(report_dir) if report_dir else R/'production/full_film_v1'/f'sequence_{sequence}';O.mkdir(exist_ok=True,parents=True);path=Path(video_path) if video_path else O/name;FF=imageio_ffmpeg.get_ffmpeg_exe();assert path.is_file(),path
 decode=subprocess.run([FF,'-v','error','-i',str(path),'-f','null','-'],capture_output=True);assert decode.returncode==0 and not decode.stderr,decode.stderr.decode()
 gen=imageio_ffmpeg.read_frames(str(path),pix_fmt='rgb24');meta=next(gen);assert tuple(meta['size'])==(1920,1080) and meta['fps']==24,meta
 n=0;black=0;changes=0;prev=None
 for b in gen:
  s=np.frombuffer(b,np.uint8).reshape(1080,1920,3)[::12,::12].astype(np.int16)
  black+=int(s.max()<8)
  if prev is not None:changes+=int(float(np.abs(s-prev).mean())>.001)
  prev=s;n+=1
 assert n==count and black==0,(n,count,black)
 motion_passed=changes>count*.80
 p=subprocess.run([FF,'-v','error','-i',str(path),'-vn','-ar','24000','-ac','1','-f','f32le','-'],capture_output=True,check=True);audio=np.frombuffer(p.stdout,'<f4');assert abs(len(audio)/24000-count/24)<.1
 assert max(abs(audio))<1
 with wave.open(str(R/'inputs/narration.wav'),'rb') as w:
  assert w.getframerate()==24000 and w.getnchannels()==1;w.setpos(round(start*24000));source=np.frombuffer(w.readframes(round(count/24*24000)),'<i2').astype(np.float32)/32768
 m=min(len(source),len(audio));corr=float(np.corrcoef(source[:m],audio[:m])[0,1]);assert corr>.98,corr
 receipt={'scope':'technical QC only, not final artistic or timing approval','sequence':sequence,'file':name,'frames':n,'fps':24,'size':[1920,1080],'durationSeconds':count/24,'sourceAudioRange':[start,start+count/24],'fullAudioVideoDecode':'passed','allblackFrames':black,'changingFramePairs':changes,'audioCorrelationToOriginalSource':corr,'audioPeakDbfs':float(20*np.log10(max(abs(audio)))),'sourceNarrationSha256':hashlib.sha256((R/'inputs/narration.wav').read_bytes()).hexdigest(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size,'motionMinimumFraction':.80,'motionFraction':changes/count,'motionPassed':motion_passed,'technicalPassed':motion_passed,'dialogueTimingReviewed':False,'artisticReviewComplete':False,'finalDeliveryReady':False}
 (O/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2));assert motion_passed,('insufficient visible motion; threshold unchanged',changes,count);return receipt
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('sequence',choices=sorted(P));p.add_argument('--video-file');p.add_argument('--report-dir');args=p.parse_args();verify(args.sequence,args.video_file,args.report_dir)
