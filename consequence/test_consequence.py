import copy,json,pathlib,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'harness'))
import consequence,book,inquiry
class TestRecords(unittest.TestCase):
    def setUp(self):self.r=json.loads((ROOT/'consequence/cycles/110.json').read_text());self.g=inquiry.graph()
    def errors(self):return consequence.validate(self.r,self.g,book.read)
    def test_valid(self):self.assertFalse(self.errors())
    def test_rejected_integrated(self):
        c=next(x for x in self.r['consequences'] if x['outcome']=='rejected');c['outcome']='retained';self.assertTrue(self.errors())
    def test_resistance_as_defeat(self):
        c=self.r['consequences'][0];c['objections'][0].update(kind='resistance',disposition='abandon');self.assertTrue(self.errors())
    def test_scope_hidden(self):
        c=next(x for x in self.r['consequences'] if x['outcome']=='qualified');c['outcome']='retained';self.assertTrue(self.errors())
    def test_missing_anchor(self):self.r['consequences'][0]['anchors'][0]['text']='impossible fake text';self.assertTrue(self.errors())
    def test_undisposed_gap(self):self.r['consequences'][0]['objections'].append(dict(kind='gap',disposition='defer',attack='x',reason='y'));self.assertTrue(self.errors())
    def test_unknown_target(self):self.r['consequences'][0]['targets']=['P999'];self.assertTrue(self.errors())
if __name__=='__main__':unittest.main()
