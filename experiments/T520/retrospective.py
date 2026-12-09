"""Post-score uncertainty and an intentional channel-label perturbation on archived returns."""
import json
from pathlib import Path
import numpy as np
from score import raw, classify, calc
cfg=json.loads(Path('inputs.json').read_text());cal=json.loads(Path('calibration.json').read_text())
case=cfg['cases'][0];n=case['n'];raw_data=raw('perpendicular.i16le.z').reshape(n,3)
pc=cal['port_counts'];rc=np.array([np.bincount(classify(row),minlength=4) for row in raw('pointer-calibration.i16le.z').reshape(3,-1)])
table=np.bincount(raw_data[:,1]*4+classify(raw_data[:,2]),minlength=12).reshape(3,4)
base=calc(table,np.asarray(pc),rc)
ledger=json.loads(Path('ledger.json').read_text())['by_case']['perpendicular'];cov=np.array(ledger['stat_covariance_of_estimates'])[:2,:2]
q=np.array([-base[1]/base[0]**2,1/base[0]])
se=np.sqrt(q@cov@q)
facts=dict(tag='retrospective; original four outcomes and frozen thresholds retained',corrected_ratio=base[1]/base[0],ratio_se_delta=se,
           ratio_expected=2/3,ratio_z=(base[1]/base[0]-2/3)/se,
           deliberately_swapped_optical_labels=calc(table[[1,0,2]],np.asarray(pc),rc).tolist(),
           deliberately_swapped_pointer_polarity=calc(table[:,[2,1,0,3]],np.asarray(pc),rc).tolist(),
           caveats=['The branch-informed T520 row generates the distribution for an aligned selected axis and does not model the causal switch circuitry.',
                    'The ideal phase controls generate known optical priors before detector noise. Their counts check the configured signs; the scattering phase is imposed and has no fitted uncertainty.',
                    'The reversed-source rigid foil in the frozen table keeps its designated lab axis even on the incorrectly loaded source. If that foil follows the actually reversed polarization its port prediction is 1 - .14644661 = .85355339. The port prediction in the primary perpendicular preparation is unchanged.',
                    'Corrected null probabilities may be slightly negative because the inverse detector estimator is unconstrained.',
                    'Pointer records are independent force-loaded digital readings in simulation. The calibration assumes stable elastic conversion from one angular quantum to one force unit.'])
Path('retrospective.json').write_text(json.dumps(facts,indent=2)+'\n')
