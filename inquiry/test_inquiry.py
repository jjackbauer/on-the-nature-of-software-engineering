import copy, json, pathlib, sys, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'harness'))
import inquiry
class InquiryTests(unittest.TestCase):
    def setUp(self):
        self.r=inquiry.records()[0]; self.g=inquiry.graph()
    def test_valid(self): self.assertEqual(inquiry.validate(self.r,self.g,set()),[])
    def test_missing_attack(self):
        self.r['objections'].pop(); self.assertIn('missing role attack',inquiry.validate(self.r,self.g,set()))
    def test_unresolved_material(self):
        self.r['objections'][0]['disposition']='defer'; self.assertIn('untracked material deferral',inquiry.validate(self.r,self.g,set()))
    def test_dependency_omission(self):
        self.r['dependent_review'].pop('P13'); self.assertIn('incomplete/excess dependent review',inquiry.validate(self.r,self.g,set()))
    def test_outcome_mismatch(self):
        self.r['outcome']='no_change'; self.assertIn('outcome/change mismatch',inquiry.validate(self.r,self.g,set()))
    def test_duplicate_cycle(self): self.assertIn('duplicate cycle id',inquiry.validate(self.r,self.g,{self.r['id']}))
    def test_invalid_disposition(self):
        self.r['objections'][0]['disposition']='compromise'; self.assertIn('invalid disposition',inquiry.validate(self.r,self.g,set()))
    def test_outside_scope(self):
        self.r['changes']['../escape']='a'*64; self.assertIn('invalid integration path',inquiry.validate(self.r,self.g,set()))
    def test_missing_fixture(self):
        self.r['evidence'][-1]['locator']='experiments/missing.json'; self.assertIn('missing fixture evidence',inquiry.validate(self.r,self.g,set()))
    def test_fixture_outputs_parse(self):
        for p in (inquiry.ROOT/'experiments').glob('*_result.json'):
            with self.subTest(file=p.name): self.assertIsInstance(json.loads(p.read_text()),dict)

class PluralTests(unittest.TestCase):
    def test_new_lenses(self):
        self.assertTrue({'luhmannian','simondonian','foucauldian','lakatosian','polanyian','brandomian'} <= inquiry.PROFILES.keys())
    def test_cross_prompt_excludes_own_attack(self):
        s=inquiry.cross_prompt('frozen','luhmannian',{'luhmannian':'OWN_SENTINEL','marxist':'RIVAL_SENTINEL'})
        self.assertIn('frozen',s);self.assertIn('RIVAL_SENTINEL',s);self.assertNotIn('OWN_SENTINEL',s)

    def test_progress_required(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-051')
        del r['progress']; self.assertIn('incomplete progress assessment',inquiry.validate(r,inquiry.graph(),set()))
    def test_invalid_cross_attack(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-051')
        r['cross_attacks'][0]['target']=r['cross_attacks'][0]['challenger']
        self.assertIn('invalid cross-attack roles',inquiry.validate(r,inquiry.graph(),set()))
    def test_cross_attacks_required(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-051')
        r['cross_attacks']=[];self.assertIn('missing cross-attacks',inquiry.validate(r,inquiry.graph(),set()))
class ProfessionTests(unittest.TestCase):
    def test_professional_lenses(self):
        self.assertTrue({'abbottian','freidsonian'} <= inquiry.PROFILES.keys())
    def test_jurisdiction_fixture(self):
        rows=json.loads((inquiry.ROOT/'experiments/jurisdiction_fixture_result.json').read_text())['rows']
        self.assertEqual(len(rows),16)
        self.assertFalse(next(r for r in rows if r['hazard'] and r['principal_conflict'] and r['evidence_visible'] and r['independent_stop'])['unsafe_release'])
        self.assertTrue(next(r for r in rows if r['hazard'] and r['principal_conflict'] and not r['evidence_visible'] and r['independent_stop'])['unsafe_release'])
class AutonomyTests(unittest.TestCase):
    def test_new_lenses(self):
        self.assertTrue({'longinoian','hirschmanian'} <= inquiry.PROFILES.keys())
    def test_shared_dependency(self):
        data=json.loads((inquiry.ROOT/'experiments/contestability_fixture_result.json').read_text())
        designs=data['designs']
        self.assertEqual(designs['two_end_to_end_domains']['single_domain_failures_survived'],3)
        self.assertEqual(designs['two_end_to_end_domains']['minimal_cut_sets'],[['assurance','external']])
        self.assertEqual(designs['independent_disposition_shared_evidence']['minimal_cut_sets'],[['sponsor'],['assurance']])
        self.assertFalse(data['challenge_common_upstream']['survives_sponsor_block'])
class MethodTests(unittest.TestCase):
    def test_new_lenses(self):
        self.assertTrue({'peircean','kuhnian','feyerabendian'} <= inquiry.PROFILES.keys())
    def test_counterframe_prompt_separates_proposal_and_authority(self):
        s=inquiry.counterframe_prompt('FROZEN','feyerabendian','ONE_FAMILY')
        for phrase in ('FROZEN','ONE_FAMILY','EXPLORATORY PROPOSAL ONLY','No deployment','stopping condition','Do not see other role outputs'):
            self.assertIn(phrase,s)
    def test_counterframe_scope_required(self):
        with self.assertRaisesRegex(SystemExit,'explicit scope'):
            inquiry.propose('P12',['kuhnian','lakatosian'],'unused',[],counterframe='feyerabendian')
    def test_search_tradeoff(self):
        d=json.loads((inquiry.ROOT/'experiments/hypothesis_space_fixture_result.json').read_text())
        s={(r['family'],r['budget']):r for r in d['summary']}
        self.assertEqual(len(d['rows']),64)
        self.assertEqual((s['incumbent',2]['accepted'],s['plural',2]['accepted']),(3,2))
        self.assertEqual((s['incumbent',3]['accepted'],s['plural',3]['accepted']),(3,6))
        self.assertEqual((s['incumbent',3]['queries'],s['plural',3]['queries']),(11,20))
        self.assertTrue(all(not r['accepted'] for r in d['rows'] if r['target'] in ('constant_zero','x_and_y_and_z')))
class RivalTests(unittest.TestCase):
    def test_rival_record_required(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-065')
        del r['counterframe'];self.assertIn('incomplete rival comparison',inquiry.validate(r,inquiry.graph(),set()))
    def test_rival_discriminator_required(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-067')
        r['counterframe']['discriminator']='';self.assertIn('incomplete rival comparison',inquiry.validate(r,inquiry.graph(),set()))
    def test_negative_verdict_preserved(self):
        r=next(x for x in inquiry.records() if x['id']=='cycle-067')
        self.assertIn('No discriminating verdict',r['counterframe']['verdict'])
        self.assertTrue(r['blockers'])
class HistoricalTests(unittest.TestCase):
    def test_new_lenses(self):
        self.assertTrue({'hegelian','whiteheadian','bhaskarian'} <= inquiry.PROFILES.keys())
    def test_equal_observations_distinct_counterfactuals(self):
        r=json.loads((inquiry.ROOT/'experiments/endogenous_conditions_fixture_result.json').read_text())['rows']
        self.assertEqual(r['induced']['before'],r['external']['before'])
        self.assertEqual(r['induced']['adopt'],r['external']['adopt'])
        self.assertNotEqual(r['induced']['no_adoption'],r['external']['no_adoption'])
    def test_task_productivity_does_not_determine_total_hours(self):
        r=json.loads((inquiry.ROOT/'experiments/endogenous_conditions_fixture_result.json').read_text())['rows']
        self.assertEqual([r[k]['adopt']['professional_hours'] for k in ('fixed','induced','external','induced_with_new_assurance')],[50,100,100,140])
if __name__=='__main__': unittest.main()
