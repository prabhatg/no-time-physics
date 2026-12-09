"""Commissioning coverage study for PROBE-0001 (sealed; uses the apparatus with throwaway seeds).
Each replicate draws fresh rehearsal-type truth (random phases in the scored ranges, random nuisances),
runs the full pipeline with 300 bootstrap replicates and records the candidate statistics."""
import json, subprocess, sys, pathlib, numpy as np
sys.path.insert(0, '/home/claude/agent-b-vault/PROBE-0001/hidden')
import make_hidden
V='/home/claude/agent-b-vault/PROBE-0001'; E='/home/claude/no-time-physics/campaign/agent-b/probes/PROBE-0001'
design=json.load(open(E+'/design.json')); design['bootstrap']['replicates']=300
pathlib.Path('design300.json').write_text(json.dumps(design))
rows=[]
for rep in range(int(sys.argv[1]), int(sys.argv[2])):
    d=pathlib.Path('rep%02d'%rep); d.mkdir(exist_ok=True)
    hidden=make_hidden.build(910000+rep, 'coverage-study', False)
    (d/'hidden.json').write_text(json.dumps(hidden))
    run=lambda cmd, cwd: subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout
    a=str(d.resolve())
    run(['python3','acquire.py',a+'/hidden.json',str(pathlib.Path('design300.json').resolve()),a+'/raw.json',a+'/sealed'], V+'/apparatus')
    run(['python3','derive_inputs.py',a+'/raw.json',str(pathlib.Path('design300.json').resolve()),a+'/derived.json',a+'/draws.npz'], E+'/evaluator')
    run(['python3','predict.py',a+'/derived.json',a+'/draws.npz',a+'/raw.json',a+'/forecast.json'], V+'/predictor')
    out=run(['python3','score.py','--raw',a+'/raw.json','--derived',a+'/derived.json','--draws',a+'/draws.npz','--design',str(pathlib.Path('design300.json').resolve()),'--outcomes',a+'/sealed/outcomes.json','--hidden',a+'/hidden.json','--out',a+'/score.json',a+'/forecast.json'], E+'/evaluator')
    s=json.load(open(d/'score.json'))
    c=s['forecasts']['B:candidate']; r3=s['forecasts']['B:R3_real_part']
    rows.append(dict(rep=rep, verdict=s['verdict'][:20], chi2=c['joint_chi2'], chi2q=c['quadrature']['joint_chi2'], r3=r3['joint_chi2'], r3q=r3['quadrature']['joint_chi2'], se=c['max_combined_se'], seq=c['quadrature']['max_combined_se'], null=s['challenge']['T3_null_orthogonal_pair']['chi2_2dof'],
        t3min=min(v['chi2_2dof'] for v in s['challenge']['T3_echo_outputs_separate']['pairs'].values()), t6=s['challenge']['T6_quadrature_separates_coherent_from_incoherent_kick']['pair_U-K2|U-D_chi2_1dof']))
    print(json.dumps(rows[-1]), flush=True)
    for f in d.glob('*.npz'): f.unlink()
    for f in (d/'sealed').glob('*.npz'): f.unlink()
json.dump(rows, open('rows_%s_%s.json'%(sys.argv[1],sys.argv[2]),'w'))
