"""Score an independent apparatus' complete issued tables against frozen law/rival covariances."""
from pathlib import Path
import argparse,json
import numpy as np
BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())


def score(raw,fore):
    weights=np.array(fore["score_weights"])
    obs={}
    misses={}
    exact=0.
    census=0
    for name,record in raw["cases"].items():
        obs[name]={}
        misses[name]={}
        for block,r in record["blocks"].items():
            count=np.array(r["counts"])
            if count.shape!=(3,3,3) or count.sum()!=D["issued_per_block"] or np.any(count<0):
                raise ValueError("incorrect issued 27-cell census")
            census+=int(count.sum())
            f=count/count.sum()
            values=weights@f.ravel()
            obs[name][block]=dict(zip(fore["channels"],values.tolist(),strict=True))
            misses[name][block]={"port":int(count[2,:,:].sum()),"source":int(count[:,2,:].sum()),"ramsey":int(count[:,:,2].sum()),
                                 "any":int(count.sum()-count[:2,:2,:2].sum()),"all":int(count[2,2,2])}
            ref=fore["nominal_candidate"][name]["blocks"][block]["latent"]
            exact=max(exact,float(np.max(np.abs(np.array(r["latent_probabilities"])-ref))))
    vector=np.array([obs[n][b][ch] for n,b,ch in D["primary_coordinates"]])
    models={}
    for mod,fc in fore["models"].items():
        cov=np.array(fc["total_covariance"])
        delta=vector-np.array(fc["center"])
        Q=float(delta@np.linalg.solve(cov,delta))
        cases={}
        for n in D["cases"]:
            primary=[]
            for b in D["block_order"]:
                for ch in fore["channels"]:
                    primary.append(abs(obs[n][b][ch]-fc["cases"][n]["blocks"][b]["readings"][ch]))
            cases[n]={"max_abs":max(primary),"all_within_diagnostic_band":bool(max(primary)<=D["se_diagnostic_bound"])}
        precise=max(fc["standard_errors"])<=D["per_marginal_precision"]
        models[mod]={"Q":Q,"bound":D["joint_99_cutoff_8dof"],"max_se":max(fc["standard_errors"]),
                     "verdict":"inconclusive" if not precise else "inside" if Q<=D["joint_99_cutoff_8dof"] else "outside",
                     "per_case_diagnostic":cases}
    return {"primary_observations":vector.tolist(),"observations":obs,"issued":census,"missing_counts":misses,
            "max_abs_vs_independent_nominal_joint":exact,"exact_pass":bool(exact<2e-12),"models":models}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--raw",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    result=score(json.loads(a.raw.read_text()),json.loads((BASE/"forecasts.json").read_text()))
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
