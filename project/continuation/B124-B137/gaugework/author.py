"""Materialize a self-contained, preregistered scoped study."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

BASE=Path(__file__).resolve().parent
def run(cmd,cwd):
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    return subprocess.run(cmd,cwd=cwd,check=True,env=env,text=True,capture_output=True).stdout

def freeze(root,spec,driver,libs,common):
    exp=spec['id']; d=root/exp; d.mkdir(parents=True)
    for lib in libs:
        shutil.copyfile(BASE/lib,d/lib)
    shutil.copyfile(BASE/driver,d/'study.py')
    import math
    if driver=='suite121.py' and spec['key'] in ('sextet','work','ramsey'):
        calibration={'observable':'fundamental Ramsey +y population','value':(1-math.sin(.40*4/3))/2,'exposure':1.,'absolute_standard_error':0.,'origin':'ideal known preparation, infinite ensemble expectation'}
    elif driver=='suite126.py':
        calibration={'observable':'isolated resonant bond transfer population','value':math.sin(.77)**2,'exposure':1.,'absolute_standard_error':0.,'origin':'ideal two-mode calibration'}
    elif driver=='suite136.py':
        calibration={'observable':'unlike-flavor transfer population','value':math.sin(.64)**2,'exposure':1.,'absolute_standard_error':0.,'origin':'ideal two-mode calibration'}
    else:
        calibration=None
    if calibration:
        (d/'calibration.json').write_text(json.dumps(calibration,indent=2)+'\n')
    (d/'kind.txt').write_text(spec['key']+'\n')
    (d/'.gitignore').write_text('__pycache__/\n')
    decision=json.loads((BASE/'selection.json').read_text())
    if decision['batch']==121 and 'Jz' in decision['sector_evidence']:
        decision.update(strong=True,intervention='The observed spin-one quadratic response selects an extra strong-drive sextet-access fixture and an off-calibration flavor-energy profile.')
    (d/'selection.json').write_text(json.dumps(decision,indent=2)+'\n')
    common+=("\n\n## Selection after the preceding public replay\n\n"+decision['preceding_finding']+"\n\n"+decision['sector_evidence']+" "+decision['intervention']+
        " See [selection record](selection.json) for the verified predecessor commit.")
    (d/'protocol.md').write_text(f"# {exp} · {spec['title']}\n\n"+spec['question']+'\n\n'+spec['protocol']+'\n\n'+common+'\n')
    (d/'forecast.md').write_text("# Registered forecasts\n\n"+spec['hypothesis']+
        "\n\nThe numeric predictions for each named preparation are in [forecast.csv](forecast.csv). The command `python study.py forecast` computes only the competing predictions. The evaluator is first invoked by `python study.py score` after this freeze.\n")
    (d/'replay.sh').write_text('#!/bin/sh\nset -eu\nexport PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1\npython3 study.py score\n')
    (d/'replay.sh').chmod(0o755)
    (d/'replay-targets.txt').write_text('paths.csv\nscores.csv\nmetrics.json\nfigure.svg\n')
    (d/'environment.txt').write_text(run([sys.executable,'-c','import platform,numpy,scipy; print(platform.python_version(), numpy.__version__, scipy.__version__)'],d)+'Columns: CPython, numpy, scipy. Linux x86_64. BLAS uses one thread.\n')
    if spec['id']=='G403':
        shutil.copyfile(BASE/'T328'/'calibration.json',d/'su3-calibration.json')
        shutil.copyfile(BASE/'su3_revision.py',d/'su3_revision.py')
        shutil.copyfile(BASE/'plaquette.py',d/'plaquette.py')
        with (d/'replay-targets.txt').open('a') as targets: targets.write('su3-revision.csv\nsu3-paths.csv\n')
    (d/'README.md').write_text(f"# {exp} · {spec['title']}\n\nRead [protocol.md](protocol.md), [forecast.md](forecast.md) and [result.md](result.md). Install the versions in environment.txt. From this directory run `sh replay.sh`. Raw prescribed histories are in [paths.csv](paths.csv), endpoint readings and diagnostics in [scores.csv](scores.csv).\n")
    run(['git','init','-q','-b','main'],d)
    run(['git','config','user.email','experiment@no-time-physics.invalid'],d)
    run(['git','config','user.name','Time in physics project'],d)
    run([sys.executable,'study.py','forecast'],d)
    run(['git','add','.'],d); run(['git','commit','-qm','Freeze protocol, numerical forecasts and held-out evaluator'],d)
    return d

def score(d,spec):
    run(['sh','replay.sh'],d)
    r=json.loads((d/'metrics.json').read_text())
    unit=spec['unit']
    headline=(f"At the 0.01 {unit} target, the candidate missed {r['candidate_fail']}/{r['cases']} cases and the competitor missed "
       f"{r['competitor_fail']}/{r['cases']}. Maximum errors were {r['worst_candidate']:.6g} and {r['worst_competitor']:.6g} {unit}, respectively.")
    text=(f"# {spec['id']} · {spec['title']}\n\n{headline}\n\nThe conditional observable spanned {r['signed_min']:+.7g} to {r['signed_max']:+.7g} {unit}. "
       f"The maximum candidate error occurred on `{r['worst_case']}`, and the maximum competing error occurred on `{r['worst_competitor_case']}`. "
       f"The largest reference refinement change was {r['refinement']:.4g}, the symmetry residual {r['symmetry']:.4g} and the independent numerical discrepancy {r['independent']:.4g}.\n\n"
       +spec['interpretation']+"\n\n"+spec['scope']+"\n\n"
       +spec.get("read_note","The simulated reader returns an ensemble expectation on funded detections. Each scheduled drive completes. Loss has probability 0.11 per issued preparation and contributes zero to the issued signal. Noisy single-projective-shot values do not have a 0.01 guarantee.")+" See [raw schedules](paths.csv), [signed errors, controls and issued rates](scores.csv), [frozen forecasts](forecast.csv) and [error figure](figure.svg).\n")
    if spec['key'] in ('work','sextet','ramsey') and (d/'plaquette.py').is_file():
        limit=.001
        text+=f"\nThe cutoff 6→7 reference stability test {'passed' if r['refinement']<=limit else 'failed'} its frozen {limit} {unit} bound. "
        if r['refinement']>limit: text+="The larger window is not a converged benchmark at this precision. "
        text+="No infinite-representation limit was established.\n"
    if spec['id']=='G403':
        import csv
        rows=list(csv.DictReader((d/'su3-revision.csv').open()))
        text+="\n## B121 SU(3) revision on new pulses\n\n"
        for name in ('ramsey','work'):
            sub=[j for j in rows if j['readout']==name]
            mae=lambda k:max(abs(float(j[k])) for j in sub)
            miss=lambda k:sum(abs(float(j[k]))>.01 for j in sub)
            text+=f"The {name} reading missed 0.01 in {miss('expanded_error')}/3 new cases with cutoff six, and {miss('old_error')}/3 with cutoff four. Largest absolute residuals were {mae('expanded_error'):.6g} and {mae('old_error'):.6g} respectively. Cutoff 10→11 shifted the reference by up to {mae('reference_10_to_11'):.4g}.\n\n"
        text+="[Frozen expanded forecasts](su3-forecast.csv) · [Signed held-out errors](su3-revision.csv)\n"
    (d/'result.md').write_text(text)
    run(['git','add','.'],d); run(['git','commit','-qm','Score frozen forecasts and preserve signed outcomes and controls'],d)
    return dict(id=spec['id'],title=spec['title'],finding=headline,level=spec['level'])
