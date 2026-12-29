import unittest
import conceptual_agency as c
class Study(unittest.TestCase):
    def test_oracles(self):self.assertGreater(c.verify()['cross_checked_queries'],1000)
    def test_reproducibility(self):self.assertEqual(c.digest(c.case(13)),c.digest(c.case(13)))
    def test_disjoint_public(self):
        for s in c.case(4)['stages']:self.assertFalse({x['query']['id'] for x in s['examples']} & set(s['answers']))
    def test_missing_wrong_and_extra(self):
        self.assertFalse(c.score({'x':1},{'answers':{}})['all_correct']);self.assertFalse(c.score({'x':1},{'answers':{'x':True}})['all_correct']);self.assertFalse(c.score({'x':1},{'answers':{'x':1,'y':2}})['all_correct'])
    def test_simple_network(self):
        e=[(0,1,5),(1,2,3),(0,2,2)];self.assertEqual(c.flow(3,e,0,2),5);self.assertEqual(c.cut(3,e,0,2),5)
    def test_blocked(self):
        w=dict(n=3,edges=[(0,1,5),(1,2,3)],balances=[1,2,3]);q=dict(kind='capacity',source=0,target=2,blocked=[1]);self.assertEqual(c.answer(w,q),0)
if __name__=='__main__':unittest.main()
