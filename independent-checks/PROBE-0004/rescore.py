"""Audit precommitments, then convert all 144 stage counts and score the two forecasters independently."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import block_diag, solve_triangular

root=Path(__file__).resolve().parent
read=lambda p:json.loads((root/p).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
tag=b'no-time-physics/PROBE-0004/Agent-A/stage-forecast/v1'
hashes={'A':sha(tag+b'\0'+(root/'salt-32.bin').read_bytes()+(root/'forecast.canonical.json').read_bytes()),
        'inputs':sha((root/'optical-and-launch-records.json').read_bytes()),'B':sha((root/'upstream/B-forecasts.json').read_bytes()),
        'stage':sha((root/'upstream/stage-and-truth.json').read_bytes())}
up=read('upstream/commitments.json')['stage_2_after_acquisition']
assert hashes=={'A':read('commitment.public.json')['commitment'],'inputs':up['public_inputs']['inputs/optical-and-launch-records.json'],
                'B':up['public_inputs']['forecasts.json'],'stage':up['sealed_truth_and_stage_json']['sha256']}
a,b,truth,records,design=[read(p) for p in ['forecast.canonical.json','upstream/B-forecasts.json','upstream/stage-and-truth.json',
                                          'optical-and-launch-records.json','design.json']]
t=records['stage_transfer']; offset=t['home_fiducial_count'];delta=t['unit_fiducial_count']-offset
v=design['stage']['per_read_variance_counts2']
result={'counting_owner':'Agent B','A_count_added':0,'commitments_verified':hashes,'stage_fiducial_counts':[offset,offset+delta],
        'stage_read_variance_counts2':v,'by_family':{},'calls':{}}
def quadratic(resid,cov):
    white=solve_triangular(np.linalg.cholesky((cov+cov.T)/2),resid,lower=True)
    return float(white@white)
for fam in ['W','I','Z']:
    readings=[]; masks=[]; preds={m:[] for m in ['A','B','rank_rule']}; mats={m:[] for m in preds}
    for bench,forecast in sorted(a['families'][fam].items()):
        lab=forecast['labels']; recs=records['families'][fam][bench]
        realized=truth['families'][fam]['benches'][bench]; other=b['families'][fam][bench]
        assert set(lab)==set(realized['stage_counts'])==set(recs['records']) and lab==other['labels'] and len(lab)==8
        stage=np.array([(realized['stage_counts'][k]-offset)/delta for k in lab])
        mask=np.array([sum(recs['records'][k])==2 for k in lab])
        assert mask.sum()==3
        readings.extend(stage.tolist());masks.extend(mask.tolist())
        for model,f in [('A',forecast),('B',other['rules']['candidate_conditioned']),('rank_rule',other['rules']['rank3_timing_only'])]:
            preds[model].extend(f['span']);mats[model].append(f['covariance'])
        g=realized['double_pulse_gain']
        result['calls'][bench]={'true_gain':g,'truth':'shorter' if g<1 else 'none','A_call':forecast['additivity_call'],
            'B_call':other['rules']['candidate_conditioned']['additivity_call']['call'],
            'mean_stage_double':float(stage[mask].mean()),'A_double_prediction':float(np.mean(np.array(forecast['span'])[mask])),
            'A_double_spread':float(np.sqrt(np.diag(np.array(forecast['covariance']))[mask][0])),
            'stage_min_double':float(stage[mask].min()),'stage_max_double':float(stage[mask].max())}
    obs=np.array(readings);mask=np.array(masks)
    assert len(obs)==48
    # Jacobian for independent count reads, shared home count and shared unit fiducial.
    J=np.column_stack([np.eye(len(obs)),obs-1,-obs])/delta
    stagecov=v*(J@J.T)
    d={}
    for model in preds:
        pred=np.array(preds[model]);pcov=block_diag(*mats[model]); cov=stagecov+pcov; resid=obs-pred
        q=quadratic(resid,cov);lim=design['thresholds']['family_chi2']
        d[model]={'chi2_48':q,'inside':bool(q<=lim),'limit':lim,'max_abs_error':float(abs(resid).max()),
                  'rms_error':float(np.sqrt(np.mean(resid**2))),'max_forecast_se':float(np.sqrt(np.diag(pcov)).max()),
                  'rank_total':int(np.linalg.matrix_rank(cov)),'rank_forecast':int(np.linalg.matrix_rank(pcov))}
        if model=='A':
            # Post-score sensitivity: recover the tiny two global commissioning-gain cross-bench blocks.
            k=np.sqrt((pred+1)**2-1); amp=design['shuttle']['supplied_fractional_offset_halfwidth']/np.sqrt(3)
            jack=np.stack([amp*k*k/np.sqrt(1+k*k),-amp*pred],axis=1);jack[mask]=0
            full=jack@jack.T;repeat=block_diag(*[full[i:i+8,i:i+8] for i in range(0,48,8)])
            d[model]['postscore_with_cross_bench_gain_chi2']=quadratic(resid,cov+full-repeat)
    result['by_family'][fam]=d
assert len(result['calls'])==18
result['missing_stage_reads']=0
print(json.dumps(result,indent=2))
