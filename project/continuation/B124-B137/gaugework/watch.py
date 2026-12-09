"""Score only after the preceding publication has been read back and verified."""
from pathlib import Path
import json,subprocess,sys,time
from author import BASE,run

repo=BASE.parent/'repo'
def released(n):
    f=BASE.parent/'publish'/f'verified-B{n}.json'
    try:
        v=json.loads(f.read_text())
        return len(v['original_archives'])==5 and v['commit']==run(['git','rev-parse','HEAD'],repo).strip()
    except (FileNotFoundError,json.JSONDecodeError): return False
def readrepo(name):
    return run(['git','show',f'HEAD:{name}'],repo)
import sys
if len(sys.argv) != 2:
    raise SystemExit("Supply one verified continuation batch number as an argument.")
for b in (121,126,131,136):
    if b != int(sys.argv[1]):
        continue
    while not released(b-1): time.sleep(.8)
    prev=json.loads(readrepo(f'docs/research/B{b-1}.json'))
    if b==121:
        other=json.loads(readrepo('docs/research/B118.json'))
        baseline=next(row for row in other['studies'] if row['id']=='T322')
        strong=('quadratic' in baseline['finding'].lower() or 'Jz' in baseline['finding'])
        why='A nonlinear spin response in an enlarged representation motivates an extra strong-drive sextet-access fixture and an off-calibration flavor-energy profile.' if strong else 'Without the spin representation split, add a weak-port control and a near-calibration weak-flavor profile.'
        observed=baseline['finding']
    else:
        prior,ident=(121,'G390') if b==126 else (126,'T341') if b==131 else (131,'T353')
        s=json.loads(readrepo(f'experiments/{ident}/metrics.json'))
        strong=s['worst_competitor']>.01
        observed=f"{ident} measured a largest calibrated-competitor error {s['worst_competitor']:.8g} in its published observable."
        if b==126:
            why='The higher-representation witness selects a strong electric-cost closed-seam stress preparation.' if strong else 'With unresolved representation leakage, prioritize a low-cost ring and a cut-seam calibration.'
        elif b==131:
            why='The gauge-clock sensitivity to an unread meter selects an asymmetric two-interval echo with a retained energy label and separately tagged detection.' if strong else 'Probe a longer, balanced echo and wider energy separation to break the still-permitted mechanisms.'
        else:
            why='The echo separated a fixed hidden packet from irreversible loss. Give the finite medium a long, tagged return after an intervening encounter with its partner.' if strong else 'Probe a short direct double visit without an intervening mode.'
    decision=dict(batch=b,predecessor=b-1,commit=run(['git','rev-parse','HEAD'],repo).strip(),preceding_finding=prev['finding'],sector_evidence=observed,intervention=why,strong=strong)
    (BASE/'selection.json').write_text(json.dumps(decision,indent=2)+'\n')
    print(f"B{b}: {why}",flush=True)
    for phase in ('freeze','score'):
        out=subprocess.run([sys.executable,str(BASE/f'b{b}.py'),phase],cwd=BASE,capture_output=True,text=True)
        if out.returncode:
            print(out.stdout,out.stderr,flush=True);raise SystemExit(out.returncode)
    print(f"B{b} scored",flush=True)
