import copy,json,pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'harness'))
import synthesis as s
class Validator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=json.loads((s.ROOT/'synthesis/cycles/130.json').read_text());cls.g=s.inquiry.graph()
    def check(self,r):return s.validate(r,self.g,s.book.read)
    def test_valid(self):self.assertEqual(self.check(self.r),[])
    def test_frozen(self):r=copy.deepcopy(self.r);r['problem']+=' altered';self.assertIn('frozen problem mismatch',self.check(r))
    def test_missing_role(self):r=copy.deepcopy(self.r);r['reviews'].pop('editor');self.assertIn('missing adversarial perspectives',self.check(r))
    def test_missing_alternative(self):r=copy.deepcopy(self.r);r['reviews']['editor']['alternative']='';self.assertIn('incomplete editor review',self.check(r))
    def test_fake_independent(self):r=copy.deepcopy(self.r);r['review_mode']='external_independent_documented';self.assertIn('missing external provenance',self.check(r))
    def test_empirical(self):r=copy.deepcopy(self.r);r['evidence_class']='observed_empirical';self.assertIn('empirical provenance absent',self.check(r))
    def test_self_certify(self):r=copy.deepcopy(self.r);r['self_certifies']=True;self.assertIn('self-certification prohibited',self.check(r))
    def test_anchor(self):r=copy.deepcopy(self.r);r['anchors'][0]['text']='nonsense absent';self.assertIn('missing anchor',self.check(r))
    def test_rejected_integrated(self):r=copy.deepcopy(self.r);r['outcome']='rejected';self.assertIn('integration/anchor mismatch',self.check(r))
if __name__=='__main__':unittest.main()
