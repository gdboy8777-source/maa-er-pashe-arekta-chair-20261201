import json,unittest
from pathlib import Path
from build_acting_breakdown import extract,generate
class TestBreakdown(unittest.TestCase):
 def test_preserves_multiline(self):
  x=extract('- **Action:** first\ncontinuation\n- **Camera:** slow');self.assertEqual(x,[{'heading':'Action','text':'first\ncontinuation'},{'heading':'Camera','text':'slow'}])
 def test_real_source_coverage(self):
  panels=json.loads(Path('production/storyboard_panels.json').read_text(encoding='utf8'));x=generate(panels)
  self.assertEqual(len(x),84);self.assertTrue(all(a['startFrame'] is None for a in x));self.assertTrue(next(a for a in x if a['shotId']=='S81')['continuityReviewRequired'])
  self.assertIn('single narrator',x[0]['dialoguePolicy'])
if __name__=='__main__':unittest.main()
