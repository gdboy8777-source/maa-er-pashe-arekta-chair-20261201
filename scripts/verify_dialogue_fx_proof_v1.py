from pathlib import Path
import sys,subprocess,json,hashlib,wave
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,'/home/user/video_tools');import imageio_ffmpeg
R=Path(__file__).resolve().parents[1];O=R/'approvals/dialogue_fx_proof_v1';V=O/'Dialogue_Lipsync_Bubble_FX_Proof_32s.mp4';FF=imageio_ffmpeg.get_ffmpeg_exe()
p=subprocess.run([FF,'-v','error','-i',str(V),'-f','null','-'],capture_output=True);assert p.returncode==0 and not p.stderr,p.stderr
it=imageio_ffmpeg.read_frames(str(V),pix_fmt='rgb24');meta=next(it);assert tuple(meta['size'])==(1920,1080) and meta['fps']==24
n=0;black=0;moving=0;prev=None;shots=[]
for b in it:
 a=np.frombuffer(b,np.uint8).reshape(1080,1920,3);s=a[::8,::8].astype(np.int16)
 black+=int(s.max()<8)
 if prev is not None:moving+=int(np.abs(s-prev).mean()>.001)
 prev=s
 if n in [61,205,320,520,615,747]:
  im=Image.fromarray(a);im.thumbnail((640,360));shots.append((40+n/24,im))
 n+=1
assert n==768 and black==0 and moving>700,(n,black,moving)
p=subprocess.run([FF,'-v','error','-i',str(V),'-vn','-ar','24000','-ac','1','-f','f32le','-'],capture_output=True,check=True)
a=np.frombuffer(p.stdout,'<f4');assert abs(len(a)/24000-32)<.08 and np.max(np.abs(a))<1
with wave.open(str(R/'approvals/narration_test_v1/narration_and_low_sfx.wav'),'rb') as w:
 assert w.getframerate()==24000 and w.getnchannels()==1 and w.getsampwidth()==2
 w.setpos(40*24000);src=np.frombuffer(w.readframes(32*24000),'<i2').astype(np.float32)/32768
m=min(len(a),len(src));cor=float(np.corrcoef(a[:m],src[:m])[0,1]);assert cor>.98,cor
features=json.loads((O/'feature_checks.json').read_text());assert all(x['face_collisions']==0 for x in features['dialogue_checks'])
contact=Image.new('RGB',(1920,780),'#f4e3c3');dr=ImageDraw.Draw(contact)
for j,(t,im) in enumerate(shots):
 x=(j%3)*640;y=(j//3)*390;contact.paste(im,(x,y));dr.text((x+12,y+366),f'Original audio: {t:.3f}s',fill='#332f30')
contact.save(O/'Decoded_Proof_Contact_Sheet.jpg',quality=94)
report={'technical_decode':'passed','resolution':meta['size'],'fps':24,'frames':n,'duration_seconds':32,'allblack_frames':black,'changing_frame_pairs':moving,'audio_peak_dbfs':float(20*np.log10(np.max(abs(a)))),'audio_correlation_to_original_test_mix_40_to_72_seconds':cor,'speaker_face_and_camera_assertions':'passed during frame generation','phoneme_alignment_verified':False,'listening_verified':False,'full_film_complete':False,'bytes':V.stat().st_size,'sha256':hashlib.sha256(V.read_bytes()).hexdigest()}
(O/'verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
