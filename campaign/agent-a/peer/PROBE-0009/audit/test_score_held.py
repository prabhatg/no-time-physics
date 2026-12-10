"""Synthetic-only tests of the independent counting and quadratic-form code."""
import itertools
import unittest
import numpy as np
import score_held as s


class PublicFixture(unittest.TestCase):
    def fixture(self):
        # An artificial cohort exercises every reachable/unreachable/missing record.
        combos=[''.join(z) for z in itertools.product('EL?','EL?','EL?','+-?')]
        columns=[''.join(z[i] for z in combos)*(s.N_MAIN//len(combos))+
                 ''.join(z[i] for z in combos[:s.N_MAIN%len(combos)]) for i in range(4)]
        primary={'issued':s.N_MAIN,**{key:{} for key in ('cells','spin_plus','spin_minus','spin_missing')}}
        for z in itertools.product('EL?',repeat=3):
            key='_'.join(s.NAMES[t] for t in z)
            v=[s.N_MAIN//len(combos)+int(combos.index(''.join(z)+spin)<s.N_MAIN%len(combos)) for spin in '+-?']
            primary['cells'][key]=sum(v)
            for field,val in zip(('spin_plus','spin_minus','spin_missing'),v):
                primary[field][key]=val
        held={'total_issued':s.N_MAIN+2*s.N_CONTROL, 'primary':primary,'controls':{}}
        lines=['\t'.join(['primary',*columns])]
        for i,tag in enumerate(('coil_off_x','second_harmonic_x')):
            signs=('+' if i==0 else '-')*(s.N_CONTROL-7) + '?'*7
            lines.append('control/'+tag+'\t'+signs)
            held['controls'][tag]={'issued':s.N_CONTROL,'plus':signs.count('+'),'minus':signs.count('-'),'missing':7}
        return ('\n'.join(lines)+'\n').encode('ascii'),held

    def test_counts_and_tamper(self):
        raw,held=self.fixture()
        y,extra=s.count_stream(raw,held)
        self.assertEqual(y.shape,(12,))
        self.assertGreater(extra['primary_missing_any_pointer'], 0)
        self.assertGreater(extra['primary_all_read_off_pattern'], 0)
        held['primary']['spin_missing']['early_early_late']+=1
        with self.assertRaises(ValueError):
            s.count_stream(raw,held)

    def test_decomposition(self):
        z=np.arange(12)/12
        cov=np.diag(np.linspace(1.,2.,12))+np.full((12,12),.88)
        pred={'labels':s.LABELS,'mean':[0.]*12,'cov':cov.tolist()}
        result=s.quadratic(z,pred)
        self.assertAlmostEqual(result['Q'],z@np.linalg.solve(cov,z))
        self.assertTrue(result['inside'])
        pred['labels']=list(reversed(s.LABELS))
        with self.assertRaises(ValueError):
            s.quadratic(z,pred)


if __name__=='__main__':
    unittest.main()
