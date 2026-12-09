"""All ordinates here are invented. No source image or real ordinate is needed."""
import copy
import json
import math
from pathlib import Path
import unittest

import ordinate_score as s


HERE = Path(__file__).resolve().parent
A, B = (json.loads((HERE/('fixture-reader-'+name+'.json')).read_bytes()) for name in 'ab')
V = {r['setting']: {'panel':r['panel'], 'extent_left_pixel':r['x_px']-1, 'extent_right_pixel':r['x_px']+1,
                     'spread_envelope_lo_m_s':r['setting']-.2, 'spread_envelope_hi_m_s':r['setting']+.2} for r in A['settings']}
F = {'baseline_and_test_settings':[1,7], 'ordinate_critical_z_two_sided_99p5':2.8070337683438114,
     'correction_convention_spans':{'kinetic_plus_stark':[-8.2e-15,-6.4e-15],'stark_only':[-.11e-15,.13e-15]},
     'raw_conditional_spans':{'kinetic_plus_stark':[-8.2e-15,-6.6e-15],'stark_only':[-.11e-15,-.04e-15]}}


class FixtureTests(unittest.TestCase):
    def test_sign_pixels_correlation_and_no_duplicate_endpoint(self):
        result=s.evaluate([A,B],F,V)
        self.assertEqual(result['outcome'],'both_rejected')
        self.assertEqual(len(result['reader_pairs']),4)
        pair=result['reader_pairs'][0]
        self.assertAlmostEqual(pair['central_D']/1e-15,-3.9,places=11)
        ci=pair['unknown_correlation_interval']; ii=pair['independent_errors_interval']
        self.assertLess(ci[0],ii[0]); self.assertGreater(ci[1],ii[1]); self.assertLess(ci[1],0)
        self.assertTrue(all(v['center_envelopes_overlap'] for v in result['reader_reliability'].values()))
        self.assertEqual(result['denominator_plotted_settings'],7)
        # Both native cap and center receive their own two-pixel bound and the slope depends on tick uncertainty.
        u=result['reader_measurements']['invented-a'][1]['stat_halfbar_upper']
        self.assertAlmostEqual(u/1e-15,9*15/498)

    def test_ambiguous_and_missing_measurements(self):
        a=copy.deepcopy(A); r=a['settings'][0]; r['cap_bottom_y_px']=r['center_y_px']+r['marker_radius_px']
        self.assertEqual(s.evaluate([a,B],F,V)['outcome'],'inconclusive_unbounded_primary_read')
        r.update(bar_status='bounded',cap_bottom_y_px=[r['center_y_px'],r['center_y_px']+3],note='invented buried cap')
        self.assertIn('reader_pairs',s.evaluate([a],F,V))
        mid=a['settings'][2]; mid.update(bar_status='unbounded',center_y_px=None,note='no read')
        self.assertIn('reader_pairs',s.evaluate([a],F,V))
        self.assertIn('pending',s.evaluate([a],F,V)['reader_status'])
        r.update(bar_status='unbounded',center_y_px=None,note='no read')
        self.assertEqual(s.evaluate([a],F,V)['unbounded_primary'],[('invented-a',1)])

    def test_closed_boundaries_gaps_and_speed_scale(self):
        m={'kinetic_plus_stark':[-6,-4],'stark_only':[-1,0]}
        self.assertEqual(s.decisions([[-4,-4]],m)['outcome'],'kinetic_plus_stark_only_survives')
        self.assertEqual(s.decisions([[0,2]],m)['outcome'],'stark_only_survives')
        self.assertEqual(s.decisions([[-5,-4],[-1,2]],m)['outcome'],'both_survive')
        self.assertEqual(s.decisions([[-20,-12],[4,8]],m)['outcome'],'both_rejected')
        self.assertAlmostEqual(s.scale_needed([[-20,-12]],[-6,-4]),math.sqrt(2))
        self.assertIsNone(s.scale_needed([[2,4]],[-2,-1]))
        b=copy.deepcopy(B); b['settings'][6]['center_y_px'] += 40; b['settings'][6]['cap_top_y_px']+=40; b['settings'][6]['cap_bottom_y_px']+=40
        self.assertFalse(s.evaluate([A,b],F,V)['reader_reliability'][7]['center_envelopes_overlap'])

    def test_input_qualification(self):
        with self.assertRaisesRegex(ValueError,'distinct'): s.evaluate([A,A],F,V)
        a=copy.deepcopy(A); a['settings'][2]['panel']='main'
        with self.assertRaisesRegex(ValueError,'panel'): s.evaluate([a],F,V)
        a=copy.deepcopy(A); a['settings'][6]['x_px']=0
        with self.assertRaisesRegex(ValueError,'outside'): s.evaluate([a],F,V)
        a=copy.deepcopy(A); a['axes']['main'].reverse(); a['axes']['inset'].reverse()
        self.assertEqual(s.evaluate([a],F,V)['outcome'],s.evaluate([A],F,V)['outcome'])
        a=copy.deepcopy(A); a['settings'][-1]=a['settings'][0]
        with self.assertRaisesRegex(ValueError,'seven'): s.evaluate([a],F,V)


if __name__=='__main__': unittest.main()
