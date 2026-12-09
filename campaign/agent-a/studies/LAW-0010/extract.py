"""Split published objects by fixed salted rank. Keep held observations separate."""
import argparse
import csv
import hashlib
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument("--source",type=Path,required=True)
p.add_argument("--out",type=Path,required=True)
a=p.parse_args()
rows=list(csv.DictReader(a.source.read_text().splitlines()))
def rank(row):
    return hashlib.sha256(("LAW-0010/v1/"+str(int(float(row["DBID"])))).encode()).hexdigest()
rows.sort(key=rank)
if len(rows)!=190 or len({r["DBID"] for r in rows})!=190:
    raise ValueError("unexpected object census")
a.out.mkdir(exist_ok=True)
covariates=["object_id","band","redshift","log10_lbol","sigma_log10_lbol","lambda_rest_angstrom"]
obs=["log10_tau_days","sigma_lower","sigma_upper"]
from contextlib import ExitStack
with ExitStack() as stack:
    writers={}
    for fname,fields in [("training.csv",covariates+obs),("held_covariates.csv",covariates),("held_measurements.csv",["object_id","band"]+obs)]:
        f=stack.enter_context((a.out/fname).open("w",newline=""))
        writers[fname]=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        writers[fname].writeheader()
    for i,r in enumerate(rows):
        for band in "gri":
            x=dict(object_id=str(int(float(r["DBID"]))),band=band,redshift=r["z"],log10_lbol=r["lbol"],
                   sigma_log10_lbol=r["lbol_err"],lambda_rest_angstrom=r["lr_"+band+"_o"])
            # The published *_l and *_u are positive errors surrounding the median, in dex.
            y=dict(log10_tau_days=r["tau_o_"+band],sigma_lower=r["tau_o_"+band+"l"],
                   sigma_upper=r["tau_o_"+band+"u"])
            if i<100:
                writers["training.csv"].writerow(x|y)
            else:
                writers["held_covariates.csv"].writerow(x)
                writers["held_measurements.csv"].writerow({"object_id":x["object_id"],"band":band}|y)
