import unittest
from propose_window_evidence import norm, partial_score,rank
class WindowEvidenceTests(unittest.TestCase):
    def test_unicode_and_words(self):
        self.assertEqual(norm('আম্মা, ভালো?'), 'আম্মা ভালো')
        self.assertGreater(partial_score('কাপটা অনেক পুরোনো', 'সে বলল কাপটা অনেক পুরোনো তারপর গেল'),.99)
    def test_empty(self):
        self.assertEqual(partial_score('', 'কিছু'),0)
    def test_ambiguous_windows_kept(self):
        windows=[{'text':'আচ্ছা','audioWindowStart':0,'audioWindowEnd':10},{'text':'আচ্ছা','audioWindowStart':20,'audioWindowEnd':30}]
        got=rank('আচ্ছা',windows)
        self.assertEqual(len(got),2)
        self.assertEqual(got[1]['windowStartSec'],20)
if __name__=='__main__':unittest.main()
