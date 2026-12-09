"""Sealed pre-freeze coverage study for PROBE-0002 with throwaway seeds (unscored, no count)."""
import json, sys, subprocess, pathlib, io, contextlib
sys.path.insert(0, '/home/claude/agent-b-vault/PROBE-0002'); sys.path.insert(0, '/home/claude/no-time-physics/campaign/agent-b/probes/PROBE-0002')
import make_specimens, rules, score
E='/home/claude/no-time-physics/campaign/agent-b/probes/PROBE-0002/design.json'
W=pathlib.Path('/home/claude/agent-b-work/p2/study'); W.mkdir(exist_ok=True)
rows=[]
for rep in range(int(sys.argv[1])):
    with contextlib.redirect_stdout(io.StringIO()):
        make_specimens.main(E, str(W/'in.json'), str(W/'sealed.json'), False, study_seed=770000+rep)
        rules.main(E, str(W/'in.json'), str(W/'fc.json'))
        score.main(E, str(W/'fc.json'), str(W/'sealed.json'), str(W/'sc.json'))
    s=json.load(open(W/'sc.json'))
    f=s['families']
    rows.append(dict(rep=rep, verdict=s['verdict'][:4], failed=[k[:2] for k,v in s['candidate_checks'].items() if not v],
        chi2={k:round(f[k]['rules']['candidate_conditioned']['joint_chi2'],1) for k in 'WIZ'},
        resolved={k:f[k]['rules']['candidate_conditioned']['benches_resolved'] for k in 'WIZ'},
        called={k:f[k]['rules']['candidate_conditioned']['pairs_called'] for k in 'WIZ'},
        wrong={k:f[k]['rules']['candidate_conditioned']['pairs_called_wrong'] for k in 'WIZ'},
        rank3_out={k:not f[k]['rules']['rank3_timing_only']['inside_joint_99'] for k in 'WIZ'},
        diag_called_I=f['I']['rules']['diag_index']['pairs_called'], diag_chi2_I=round(f['I']['rules']['diag_index']['joint_chi2'],1),
        g597_miss={k:f[k]['g597_two_colour']['misses_above_tolerance'] for k in 'WIZ'}, bracket=all(f[k]['positivity_bracket_contains_stage'] for k in 'WIZ')))
json.dump(rows, open(W/'rows.json','w'))
import numpy as np
n=len(rows)
print(n,'replicates; PASS', sum(r['verdict']=='PASS' for r in rows))
from collections import Counter
print('failed checks:', Counter(k for r in rows for k in r['failed']))
for k in 'WIZ':
    c=np.array([r['chi2'][k] for r in rows]); print(k,'candidate chi2 mean %.1f (48 expected) 99th pct %.1f exceed 73.68: %d'%(c.mean(), np.percentile(c,99), (c>73.68).sum()))
print('I: benches resolved distribution', Counter(r['resolved']['I'] for r in rows))
print('I: pairs called distribution', sorted(Counter(r['called']['I'] for r in rows).items()))
print('Z: pairs called distribution', sorted(Counter(r['called']['Z'] for r in rows).items()), 'Z resolved', Counter(r['resolved']['Z'] for r in rows))
print('wrong calls any family:', sum(sum(r['wrong'].values())>0 for r in rows))
print('rank3 outside region W/I/Z:', [sum(r['rank3_out'][k] for r in rows) for k in 'WIZ'])
print('diag pairs called in I:', sorted(Counter(r['diag_called_I'] for r in rows).items()))
print('g597 misses min W/I/Z:', [min(r['g597_miss'][k] for r in rows) for k in 'WIZ'], 'bracket ok all:', all(r['bracket'] for r in rows))
