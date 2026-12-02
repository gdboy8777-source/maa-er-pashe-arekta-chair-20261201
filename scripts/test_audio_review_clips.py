import tempfile,unittest,wave
from pathlib import Path
from build_audio_review_clips import select,write_clips
ROW={'sentenceId':'T001','script':'test','windowEvidence':[{'windowStartSec':1,'windowEndSec':2,'lexicalScore':0.9}]}
class TestReviewClips(unittest.TestCase):
 def test_selection(self):
  x=select([ROW],['T001'],.5)[0];self.assertEqual((x['clipStartSec'],x['clipEndRequestedSec']),(.5,2.5));self.assertIn('COARSE',x['warning'].upper())
 def test_bad_ids_and_padding(self):
  for ids,pad in [(['T999'],1),(['T001','T001'],1),(['T001'],-1)]:
   with self.assertRaises(ValueError):select([ROW],ids,pad)
 def test_audio_clips_are_sample_exact(self):
  with tempfile.TemporaryDirectory() as d:
   wav=Path(d)/'in.wav'
   with wave.open(str(wav),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(10);f.writeframes(b'\0\0'*30)
   out=Path(d)/'out';selected=select([ROW],['T001'],.5);write_clips(wav,selected,out)
   with wave.open(str(out/'T001.wav'),'rb') as f:self.assertEqual(f.getnframes(),20)
   self.assertEqual(selected[0]['actualClipStartSec'],.5);self.assertEqual(selected[0]['actualClipEndSec'],2.5)
if __name__=='__main__':unittest.main()
