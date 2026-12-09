"""Wait for a completed fetched release before selecting and testing its successor."""
from pathlib import Path
import json,subprocess,time,traceback
from form import write_studies
from summarize import finish
R=Path(__file__).resolve().parents[1];W=R.parent
CHOICES={
123:("T330","A source redistribution changes the central clock while a scalar recipe loses pressure information. Test a different missing signed contribution: convert the finite actuator's recoil to the incident traveler frame, then compare a calibrated torque clock, two null-front counters, and a spatial reading at the second encounter.","If pressure alternatives are unresolved, reduce recoil speeds and compare the kinetic calibration near its reference."),
128:("T343","The finite-compactness clock comparison separated two laws that match the weak calibration. In the recoil clock, a one-impulse fit likewise does not specify a new material's response. Apply a local inverse in a second clock and compare simultaneous control, finite latency, and a calibration-degenerate material on new impacts.","If the finite-compactness approximation is unresolved, work close to a small local recoil. The null and low-latency controls diagnose whether the transfer is identifiable."),
133:("T357","The endpoint redshift is shared even though the rate contains additional physical information. Use the analogous equal endpoint in two compensated local drives: four kicks sum to zero in either order, while a rotating spin and an independently marked deformable sheet can record the order.","When the endpoint/drift test cannot resolve the histories, measure a pair of orthogonal local quadratures and independent sheet markers under modest recoils.")}
import sys
if len(sys.argv) != 2:
    raise SystemExit("Supply one verified continuation batch number as an argument.")
for b,(key,high,low) in CHOICES.items():
    if b != int(sys.argv[1]):
        continue
    dest=R/f"B{b}.json"
    if dest.exists():continue
    f=W/"publish"/f"verified-B{b-1}.json"
    while not f.exists():time.sleep(2)
    for attempt in range(16):
        try:
            report=json.loads(f.read_text());rev=report["commit"];assert len(report["original_archives"])==5
            info=json.loads(subprocess.check_output(["git","-C",W/"repo","show",f"{rev}:experiments/{key}/summary.json"]))
            break
        except (json.JSONDecodeError,AssertionError,subprocess.CalledProcessError):
            time.sleep(1)
    high_ok=info["passed"]==info["cases"] and info["rival_passed"]<info["cases"]
    why=f'The verified {key} candidate passed {info["passed"]}/{info["cases"]} and its rival {info["rival_passed"]}/{info["cases"]} at its own uncertainty or numerical criterion. '+(high if high_ok else low)
    why+=(" Include two stronger-recoil trials with contrasting first-target velocities." if high_ok else " Include two weak-recoil trials near the reference.")
    write_studies(b,why,"stronger" if high_ok else "moderate")
    finish(b)
    print(f"B{b} ready",flush=True)
