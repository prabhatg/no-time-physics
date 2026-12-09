"""Sealed pre-freeze coverage study for PROBE-0003 with throwaway seeds (unscored, no count)."""
import json, subprocess, sys, pathlib
V='/home/claude/agent-b-vault/PROBE-0003'; E='/home/claude/no-time-physics/campaign/agent-b/probes/PROBE-0003'
W=pathlib.Path('/home/claude/agent-b-work/p3/coverage')
design=json.load(open(E+'/design.json')); design['bootstrap']['replicates']=300
(W/'design300.json').write_text(json.dumps(design)); D=str(W/'design300.json')
run=lambda cmd, cwd: subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout
rows=[]
for rep in range(int(sys.argv[1]), int(sys.argv[2])):
    d=W/('rep%02d'%rep); d.mkdir(exist_ok=True); a=str(d)
    run(['python3','make_hidden_hold.py',a+'/hidden.json','--seed',str(930000+rep)], V+'/hidden')
    run(['python3','acquire_hold.py',a+'/hidden.json',D,a+'/raw.json',a+'/sealed'], V+'/apparatus')
    run(['python3','derive_hold.py',a+'/raw.json',D,a+'/derived.json',a+'/draws.npz'], E+'/evaluator')
    run(['python3','predict_hold.py',a+'/derived.json',a+'/draws.npz',a+'/raw.json',a+'/forecast.json'], V+'/predictor')
    run(['python3','score_hold.py','--raw',a+'/raw.json','--derived',a+'/derived.json','--draws',a+'/draws.npz','--design',D,'--outcomes',a+'/sealed/outcomes.json','--hidden',a+'/hidden.json','--out',a+'/score.json',a+'/forecast.json'], E+'/evaluator')
    s=json.load(open(d/'score.json')); f=s['forecasts']
    row=dict(rep=rep, verdict=s['verdict'][:4], cand=[round(f['B:candidate'][k]['chi2'],1) for k in ('registered','quadrature','reference')],
             se=[round(f['B:candidate'][k]['max_combined_se'],5) for k in ('registered','quadrature')],
             r1=round(f['B:R1_contact_only']['registered']['chi2']), r2=[round(f['B:R2_real_part_dephasing'][k]['chi2'],1) for k in ('registered','reference')],
             r3=[round(f['B:R3_sign_blind'][k]['chi2'],1) for k in ('registered','quadrature')], clocks_rms=round(s['two_clocks_rms_difference'],4))
    rows.append(row); print(json.dumps(row), flush=True)
    for g in list(d.glob('*.npz'))+list((d/'sealed').glob('*.npz')): g.unlink()
json.dump(rows, open(W/('rows_%s_%s.json'%(sys.argv[1],sys.argv[2])),'w'))
