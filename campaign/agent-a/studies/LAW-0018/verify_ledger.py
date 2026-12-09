"""Rebuild the LAW-0018 counts and field-energy ledger from all issued words."""
import argparse
import hashlib
import json
import numpy as np
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--raw",required=True,type=Path)
p.add_argument("--ledger",required=True,type=Path)
p.add_argument("--settings",required=True,type=Path)
args=p.parse_args()
raw=json.loads(args.raw.read_text()); design=json.loads(args.settings.read_text())
if hashlib.sha256(args.ledger.read_bytes()).hexdigest()!=raw["ledger_sha256"]:
    raise ValueError("Ledger checksum disagreement")
z=np.load(args.ledger,allow_pickle=False)
by_case={}; all_issued=all_incomplete=0
for case,ops in design["cases"].items():
    errors=[]; missing=0; total=0
    for block in design["block_order"]:
        entry=raw["cases"][case]["blocks"][block]
        a=z[case+"__"+block].astype(int)
        if len(a)!=entry["issued"] or len(a)!=design["issued_per_block"] or a.min()<0 or a.max()>=864:
            raise ValueError("Invalid packed issue words")
        field=(a//27)//8
        latent=(a//27)%8
        measured=a%27
        n=entry["issued"]
        truth_hist=np.bincount(latent,minlength=8)/n
        errors.append(float(np.max(abs(truth_hist-np.array(entry["latent_probabilities"]).ravel()))))
        hist=np.bincount(27*field+measured,minlength=108).reshape(4,27)
        np.testing.assert_array_equal(hist,entry["pooled_by_field_history"])
        np.testing.assert_array_equal(hist.sum(axis=0).reshape(3,3,3),entry["counts"])
        if not ops["swap"] and np.sum(hist[[1,2]]):
            raise ValueError("Retained field changed sign")
        diff=(field%2)-(field//2)
        np.testing.assert_array_equal(np.bincount(diff+1,minlength=3),entry["signed_active_field_energy_change_counts_minus_zero_plus"])
        assert abs(diff.sum()*design["source_gap"]+entry["signed_spare_energy_change_sum"])<1e-12
        missing+=int(((measured//9==2)|((measured//3)%3==2)|(measured%3==2)).sum())
        total+=n
    by_case[case]={"issued":total,"any_missing":missing,"largest_truth_sampling_difference":max(errors)}
    all_issued+=total;all_incomplete+=missing
print(json.dumps({"issues_decoded":all_issued,"incomplete":all_incomplete,"by_case":by_case},indent=2))
