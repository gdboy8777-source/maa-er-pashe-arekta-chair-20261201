import unittest
from validate_timing_map import validate,TOTAL_FRAMES
class TestTiming(unittest.TestCase):
    def make(self):
        return {'review_status':'human_audio_reviewed','reviewer':'Example reviewer','fps':24,'duration_frames':TOTAL_FRAMES,
                'shots':[{'start_frame':0,'end_frame':100,'panel_ids':['S01'],
                          'dialogue':[{'start_frame':4,'end_frame':20,'speaker':'Mitu','kind':'character_dialogue'}]},
                         {'start_frame':100,'end_frame':TOTAL_FRAMES,'panel_ids':['S02'],'dialogue':[]}]}
    def test_valid_structure_not_accuracy(self):self.assertEqual(validate(self.make(),{'S01','S02'}),[])
    def test_gap_and_missing_panel(self):
        x=self.make();x['shots'][1]['start_frame']=101;x['shots'][1]['panel_ids']=['S01']
        e=' '.join(validate(x,{'S01','S02'}));self.assertIn('gap or overlap',e);self.assertIn('missing storyboard',e)
    def test_no_unreviewed_or_voiceover_lipsync(self):
        x=self.make();x['review_status']='draft';x['shots'][0]['dialogue'][0]['kind']='voiceover'
        e=' '.join(validate(x,{'S01','S02'}));self.assertIn('human_audio_reviewed',e);self.assertIn('only character dialogue',e)
    def test_outside_shot_and_bool(self):
        x=self.make();x['shots'][0]['dialogue'][0]['end_frame']=101;x['shots'][1]['start_frame']=True
        e=' '.join(validate(x,{'S01','S02'}));self.assertIn('dialogue span outside',e);self.assertIn('integer frame bounds',e)
if __name__=='__main__':unittest.main()
