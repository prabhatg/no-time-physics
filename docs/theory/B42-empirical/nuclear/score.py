import json, math, csv
from pathlib import Path
from forecast import HBARC

p=json.loads(Path("predictions.json").read_text())
target=json.loads(Path("capture.json").read_text())
b=target["B_MeV"]
rows=[("threshold_zero_range",p["threshold"]["threshold_B_MeV"],p["calibration_u"]["threshold_B_MeV"])]
rows += [(f"range_fit_{r['cutoff_MeV']}MeV",r["B_MeV"],r["nominal_u_uncorrelated_MeV"]) for r in p["free_range"]]
with Path("scores.csv").open("w",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(["model","predicted_B_MeV","calibration_u_MeV","capture_B_MeV","capture_u_MeV","prediction_minus_capture_MeV","fractional_error_percent"])
    for lab,pred,u in rows:
        w.writerow([lab,*(format(x,".12g") for x in (pred,u,b,target["u_MeV"],pred-b,100*(pred/b-1)))])
a=p["threshold"]["triplet_fm"]
kap=math.sqrt(2*p["threshold"]["mu_MeV"]*b)/HBARC
required=2*(kap-1/a)/kap**2
Path("pole_inversion.json").write_text(json.dumps(dict(target_kappa_per_fm=kap,range_required_fm=required,
    kappa_times_range=kap*required,range_over_scattering_length=required/a),indent=2)+"\n")
