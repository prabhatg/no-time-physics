"""Use only after the previous public release is verified."""
from pathlib import Path
import json, shutil, subprocess, sys, itertools, csv, math
from register import PLANS,INPUTS
W=Path(__file__).resolve().parents[2];R=W/"lane118"
def go(d,*args,capture=False):
    return subprocess.run(args,cwd=d,check=True,stdout=subprocess.PIPE if capture else subprocess.DEVNULL,text=True).stdout
def write_studies(b,why,regime="moderate"):
    prev=W/"publish"/f"verified-B{b-1}.json"
    if not prev.exists():raise ValueError("prior verification pending")
    verify=json.loads(prev.read_text())
    if len(verify["original_archives"])!=5:raise ValueError("prior archive count")
    prior=verify["commit"]
    if prior!=go(W/"repo","git","rev-parse","HEAD",capture=True).strip():raise ValueError("prior head differs")
    data=[]
    offsets={123:0.,128:.035,133:.075};o=offsets[b]
    # Including both moderate and strong recoils, and a positive-moving second actuator.
    for i,(m,Y,a1,a2) in enumerate(itertools.product((1.,1.35),(.46+o,.91+o),(-.18-o,.09+o),(-.57-o,-.26-o,.24+o))):
        data.append([m,2.4+.05*(i%3),3.8+.12*(i%4),Y,a1,a2,2.25+.31*(i%5)+o,1.2+.05*(i%6)])
    # Separate cross-instrument preparations. A freshly powered first actuator receives the 
    # B119/B122 calibrated source impulse. Moment conversion uses c=25 in B119 velocity units.
    cross_inputs={}
    for drive in (-2.,-1.,1.,2.):
        idx=len(data);M=2.9;incident=math.asinh(.8*drive/(25*M))
        cross_inputs[str(idx)]=dict(charge_drive=drive,kappa=.8,c_conversion=25,actuator_mass=M)
        data.append([1.18,M,3.7,.78+o,incident,-.56-o,2.8+o,1.34])
    # A predeclared response to the preceding checkpoint. Stronger recoil helps a signed
    # actuator observable when the predecessor separated internal states; the low-load
    # diagnostic is used when its calibration or numerical resolution was limiting.
    for sign in (-1,1):
        first_y=(.17*sign if regime=="stronger" else .025*sign)
        incoming_y=(1.12+o if regime=="stronger" else .34+o)
        data.append([1.21,3.1,4.2,incoming_y,first_y,-.65-o,3.4,1.28])
    levels={123:"Actuator-recoil and clock/ruler transfer subject to supplied collision and propagation laws",128:"Independent clock or mechanical readout after a calibrated compensation intervention",133:"Common calibrated local input across drive order, clock and sheet; separate response laws supplied"}
    for eid,title,estimate,observed,rival,units,expected,q,detail in PLANS[b]:
        d=R/eid;d.mkdir(exist_ok=False)
        controls=["exchange1","exchange2","count_est","tau","free_z","bare_z","radar","length","echo","other_bare_z","other_bare_gap"]
        if b>=128:controls+=["instant_error","lag_error","short_error","controller_energy","elastic_work","other_instant_z","other_instant_error"]
        if b>=133:controls+=["zy_area","yz_area","zero_spin_split","spin_xy_split","half_spin_split","span_split"]
        cfg=dict(id=eid,title=title,batch=b,estimate=estimate,observable=observed,rival=rival,
                 units=units,controls=controls,cases=data,cross_inputs=cross_inputs,reason=why,level=levels[b],prior_commit=prior)
        (d/"study.json").write_text(json.dumps(cfg,indent=2)+"\n")
        for p in ("run.py","probes.py","collision.py"):shutil.copyfile(R/"mechanics"/p,d/p)
        (d/"protocol.md").write_text(f"# {eid} · {title}\n\n{q}\n\n{detail}\n\n## Selection after B{b-1}\n\n{why} Prior verified commit {prior}. Cases and held preparations are frozen in study.json.\n\n{INPUTS}\n")
        (d/"forecast.md").write_text(f"# Prediction for {eid}\n\n{detail} Freeze the numerical cases in forecast.csv before invoking the independent evaluator. The candidate is expected to pass the individual 0.01 {units} threshold on every returned path; the rival is expected to fail it on one or more. All failed cases and nulls retain their original score.\n")
        (d/"environment.txt").write_text((R/"T320"/"environment.txt").read_text())
        (d/".gitignore").write_text("__pycache__/\n")
        (d/"replay.sh").write_text("#!/usr/bin/env bash\nset -euo pipefail\nexport PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1\npython3 run.py forecast\npython3 run.py score\n")
        (d/"replay.sh").chmod(0o755);(d/"replay-targets.txt").write_text("forecast.csv\npaths.csv\nscores.csv\nfigure.svg\n")
        if b==133:
            shutil.copyfile(R/"mechanics"/"identity.py",d/"identity.py")
            with (d/"replay.sh").open("a") as fh:fh.write("python3 identity.py\n")
            with (d/"replay-targets.txt").open("a") as fh:fh.write("identity.txt\n")
            with (d/"environment.txt").open("a") as fh:
                import sympy
                fh.write("SymPy "+sympy.__version__+" (exact polynomial identity)\n")
        go(d,"git","init","-q","-b","main");go(d,sys.executable,"run.py","forecast")
        go(d,"git","add",".");go(d,"git","commit","-qm","Freeze selected held preparations, calibration, competing forecasts and evaluator")
    for row in PLANS[b]:
        eid=row[0];go(R/eid,"bash","replay.sh")
if __name__=="__main__":write_studies(int(sys.argv[1]),sys.argv[2])
