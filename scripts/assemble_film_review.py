"""Assemble every technically verified frame with one continuous original narration.
Produces a full-length REVIEW export. Never invents artistic/listening certification.
"""
from pathlib import Path
import argparse,json,os,hashlib,subprocess,urllib.request,urllib.error,zipfile,shutil
import imageio_ffmpeg
from verify_film_sequence import P,verify
R=Path(__file__).resolve().parents[1];O=R/'production/full_film_v1/full_review';REPO='gdboy8777-source/maa-er-pashe-arekta-chair-20261201'
PINNED={'01':15642489319,'02':15642988176,'03':15645100234,'04':15648346228}
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kw):return None

def api(path):
 headers={'User-Agent':'maa-chair-assembly','Accept':'application/vnd.github+json'}
 if os.environ.get('GH_TOKEN'):headers['Authorization']='Bearer '+os.environ['GH_TOKEN']
 return urllib.request.Request('https://api.github.com/repos/'+REPO+path,headers=headers)

def download_run(run):
 with urllib.request.urlopen(api(f'/actions/runs/{run}/artifacts?per_page=100'),timeout=60) as f:arts=json.load(f)['artifacts']
 chosen=dict(PINNED)
 for art in arts:
  for sid in P:
   if art['name'].startswith('film-sequence-'+sid+'-') and not art['expired']:chosen[sid]=art['id']
 assert all(sid in chosen for sid in P),'This run must supply missing sequences 05, 06 and 07'
 for sid,aid in chosen.items():
  # Do not forward the GitHub authorization header to the signed storage redirect.
  if os.environ.get('GH_TOKEN'):
   try:
    with urllib.request.build_opener(NoRedirect).open(api(f'/actions/artifacts/{aid}/zip'),timeout=60) as f:data=f.read()
   except urllib.error.HTTPError as e:
    assert e.code==302,e.code
    with urllib.request.urlopen(e.headers['Location'],timeout=90) as f:data=f.read()
  else:
   with urllib.request.urlopen(f'https://nightly.link/{REPO}/actions/artifacts/{aid}.zip',timeout=90) as f:data=f.read()
  zpath=O/f'sequence_{sid}.zip';zpath.write_bytes(data);cache=O/'downloads'/sid;cache.mkdir(parents=True,exist_ok=True)
  with zipfile.ZipFile(zpath) as z:
   assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in z.namelist())
   z.extractall(cache)
  receipt=next(cache.rglob('verification.json'));v=json.loads(receipt.read_text());video=next(cache.rglob(v['file']))
  assert v['technicalPassed'] and v['sequence']==sid and hashlib.sha256(video.read_bytes()).hexdigest()==v['sha256']
  dest=R/'production/full_film_v1'/f'sequence_{sid}';dest.mkdir(exist_ok=True)
  shutil.copyfile(video,dest/video.name);shutil.copyfile(receipt,dest/'verification.json')
  (dest/'remote_origin.json').write_text(json.dumps({'artifactId':aid,'sha256MatchesRunnerReceipt':True,'downloadedForAssemblyRun':str(run)},indent=2)+'\n')
  print('Verified remote artifact',sid,aid,flush=True)

def assemble():
 ff=imageio_ffmpeg.get_ffmpeg_exe();sources=[];rows=[]
 for sid,(start,n,name) in P.items():
  d=R/'production/full_film_v1'/f'sequence_{sid}';v=json.loads((d/'verification.json').read_text());p=d/name
  assert v['technicalPassed'] and v['frames']==n and v['allblackFrames']==0
  assert v['audioCorrelationToOriginalSource']>.98
  assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256']
  silent=O/f'part_{sid}_video_only.mp4'
  subprocess.run([ff,'-v','error','-y','-i',str(p),'-map','0:v:0','-an','-c:v','copy',str(silent)],check=True)
  sources.append({'sequence':sid,'frames':n,'sha256':v['sha256'],'technicalPassed':True})
  rows+=['file '+repr(str(silent)),f'duration {n/24:.12f}']
 concat=O/'review.ffconcat';concat.write_text('ffconcat version 1.0\n'+'\n'.join(rows)+'\n')
 video=O/'full_video_only.mp4'
 subprocess.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-an','-c:v','copy','-frames:v','22748',str(video)],check=True)
 output=O/'Maa_er_Pashe_Arekta_Chair_Full_Review_1080p.mp4'
 subprocess.run([ff,'-v','error','-y','-i',str(video),'-i',str(R/'inputs/narration.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t',str(22748/24),'-movflags','+faststart',str(output)],check=True)
 # Reuse every strict technical gate on the complete, decoded export.
 P['FULL']=(0,22748,output.name);receipt=verify('FULL',output,O)
 receipt.update(scope='Full-length production REVIEW export; not artistically/listening-certified final',segments=sources,sourceNarrationUsedOnceContinuously=True,voiceRegenerated=False,voiceTimeStretched=False,reviewNeeded=['Full continuous visual and listening review','Dialogue word timings and phoneme accuracy','All critical prop/cloth/body contacts','Environment research quota and geography continuity'],finalDeliveryReady=False)
 (O/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
 (O/'REVIEW_NOTES.md').write_text('# Full-length film production review\n\nAll seven code-animated segments are included at 1920×1080 and 24 fps. The original narration is muxed ONCE across the entire film, without cutting, voice generation or time stretch. Segment AAC tracks are discarded to avoid padding at joins.\n\nThis is a full-length REVIEW export, not a claim of completed listening, exact phoneme alignment or final artistic certification. Technical checks are recorded in verification.json. The original fail-closed final Remotion preparation gate remains intact.\n\nPending: complete continuous visual/listening review, critical hand/prop/cloth contact refinement, unverified dialogue anchors, environment research quota and the unresolved old-cup location transition. Do not certify these by changing flags.\n')
 print('FULL REVIEW EXPORT COMPLETE',output.name,output.stat().st_size,flush=True)
 return output

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--download-run');args=p.parse_args();O.mkdir(exist_ok=True,parents=True)
 if args.download_run:download_run(args.download_run)
 assemble()
