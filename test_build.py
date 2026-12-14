import unittest
import pandas as pd
from build import batting,ranks
class Tests(unittest.TestCase):
 def test_notout(self): self.assertEqual(batting(pd.DataFrame(dict(runs=[40,20],faced=[30,20],outs=[0,1],missing=[False,False])))['avg'],60)
 def test_ties(self): self.assertEqual(ranks([100,100,80]),[1,1,3])
 def test_missing(self): self.assertIsNone(batting(pd.DataFrame(dict(runs=[50],faced=[0],outs=[0],missing=[True])))['sr'])
if __name__=='__main__': unittest.main()
