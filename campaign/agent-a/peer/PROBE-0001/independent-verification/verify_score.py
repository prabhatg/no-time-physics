"""Agent A reproduction of the registered PROBE-0001 comparison from released inputs.

All official tests use observed + prediction covariance. Per-setting survival and
paired shared-calibration sensitivity are separate diagnostics. This independent
implementation contains no imports from Agent B's science or scoring code.
"""
import argparse
import json
from pathlib import Path
import numpy as np


def load(path):
    return json.loads(Path(path).read_text())


def readout(c,r):
    """Solve the weighted response equations using SVD, including all nine cells."""
    y=c/c.sum()
    p=np.linalg.lstsq(r,y,rcond=None)[0]
    for _ in range(3):
        noise=np.sqrt(np.maximum(r@p,.5/c.sum()))
        p=np.linalg.lstsq(r/noise[:,None],y/noise,rcond=None)[0]
    return np.array([p[1]+p[3],p[2]+p[3],p[3]])


def estimate(counts,rs,labels):
    rng=np.random.default_rng(21802)
    data=np.zeros((len(rs),len(labels),4))
    for b,r in enumerate(rs):
        for j,lab in enumerate(labels):
            h=counts[lab][0]; q=counts[lab][1]
            if b:
                h=rng.multinomial(h.sum(),h/h.sum())
                q=rng.multinomial(q.sum(),q/q.sum())
            data[b,j,:3]=readout(h,r)
            data[b,j,3]=readout(q,r)[0]
    return data


def qstat(res,cov):
    return float(res@np.linalg.solve(cov,res))


def summarize(observations,mu,cov,limit,block):
    y=observations[0]
    delta=y-mu
    obs_cov=np.cov(observations[1:],rowvar=False)
    total=obs_cov+cov
    q=qstat(delta,total)
    se=np.sqrt(np.diag(total))
    dfcutoff=9.210340371976184 if block==2 else 6.6348966010212145
    by={}
    for j in range(0,len(y),block):
        ix=slice(j,j+block)
        qq=qstat(delta[ix],total[ix,ix])
        by[f"H{1+j//block:02}"]={"Q":qq,"residual":delta[ix].tolist(),"inside_diagnostic_99":qq<=dfcutoff}
    return {"Q":q,"limit":limit,"inside":bool(q<=limit),"max_combined_se":float(se.max()),
            "precision":bool(se.max()<=.003),"by_setting":by}


def registered_models(derived,raw,draws,labels,docs):
    values=np.vstack(([derived["point"][k] for k in derived["names"]],draws["draws"]))
    names={k:i for i,k in enumerate(derived["names"])}
    models={}
    for doc in docs:
        for name,model in (doc.get("models") or {doc["model"]:doc}).items():
            key=f"{doc['agent']}:{name}"
            conf={}
            for tag,vars,field in (("registered",("dark","one_recoil"),"covariance"),
                                 ("quadrature",("dark_quadrature",),"covariance_quadrature")):
                if all(all(v in model["settings"][l] for v in vars) for l in labels):
                    target=[l+":"+v for l in labels for v in vars]
                    indices=[model[field]["order"].index(k) for k in target]
                    conf[tag]=(np.asarray([model["settings"][l][v] for l in labels for v in vars]),
                               np.asarray(model[field]["matrix"])[np.ix_(indices,indices)])
            conf["coincidence"]=[model["settings"][l].get("dark_and_one") for l in labels]
            models[key]=conf
    for kind in ("R1_nominal","R2_nominal"):
        v=[]
        for l in labels:
            w=np.array(raw["settings"][l]["holdout_switch_counts"],float)
            q=(w[0]*values[:,names["q_bisector:s0"]]+w[1]*values[:,names["q_bisector:s1"]])/w.sum()
            contrast=1-values[:,names[l+":abs_kappa_tomo"]] if kind=="R1_nominal" else 1
            v.extend((q*4/9*contrast,q*8/81*contrast))
        mat=np.stack(v,axis=1)
        models["B:"+kind]={"registered":(mat[0],np.cov(mat[1:],rowvar=False))}
    return models


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--outcomes",required=True)
    p.add_argument("--hidden",required=True)
    p.add_argument("--forecasts",nargs="+",required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--replicates",type=Path)
    args=p.parse_args()
    derived=load(args.inputs/"derived-inputs.json")
    raw=load(args.inputs/"raw-counts.json")
    draws=np.load(args.inputs/"derived-draws.npz",allow_pickle=False)
    assert draws["names"].tolist()==derived["names"]
    labels=sorted(raw["settings"])
    out=load(args.outcomes)["settings"]
    truth=load(args.hidden)["settings"]
    counts={l:[np.array(out[l][t]).sum(axis=0) for t in
               ("holdout_counts_by_switch","quadrature_counts_by_switch")] for l in labels}
    assert all(c.shape==(9,) and c.min()>=0 and c.sum()==100000 for h in counts.values() for c in h)
    rs=np.concatenate(([derived["response_matrix_recorded_by_latent"]],draws["response"]),axis=0)
    obs=estimate(counts,rs,labels)
    if args.replicates: np.save(args.replicates,obs)
    models=registered_models(derived,raw,draws,labels,[load(f) for f in args.forecasts])
    matrix=obs[:,:,:2].reshape(len(obs),-1)
    results={}
    for name,pred in models.items():
        rec={"registered":summarize(matrix,*pred["registered"],37.56623478662507,2)}
        if "quadrature" in pred:
            rec["quadrature"]=summarize(obs[:,:,3],*pred["quadrature"],23.209251158954356,1)
        if pred.get("coincidence") and all(v is not None for v in pred["coincidence"]):
            rec["coincidence_residual"]=(obs[0,:,2]-np.array(pred["coincidence"])).tolist()
        results[name]=rec
    findings={}
    ci=np.array(derived["covariance"])
    names={k:i for i,k in enumerate(derived["names"])}
    points=derived["point"]
    member={truth[l]["member"]:l for l in labels}
    classes=sorted({truth[l]["tomogram_class"] for l in labels})
    nominal=models["B:R1_nominal"]["registered"][0].reshape(len(labels),2)
    findings["T1"]={cl:float(np.ptp(nominal[[j for j,l in enumerate(labels) if truth[l]["tomogram_class"]==cl]],axis=0).max()) for cl in classes}
    echo_cov=np.cov(matrix[1:],rowvar=False)
    paired=(("U-E","U-K1"),("U-E","U-K2"),("P-E","P-K"),("U-K2q","U-Dq"))
    t2={};t3={}
    def paired_delta(i,j):
        a=np.zeros((2,2*len(labels)))
        a[:,2*i:2*i+2]=np.eye(2)
        a[:,2*j:2*j+2]=-np.eye(2)
        return a
    for s,t in paired+(("U-K2","U-D"),("O-E","O-K")):
        l,m=member[s],member[t]
        i,j=labels.index(l),labels.index(m)
        b=paired_delta(i,j)
        if (s,t)!=("O-E","O-K"):
            keys=[v+":"+quadr for v in (l,m) for quadr in ("kappa_re","kappa_im")]
            sub=[names[v] for v in keys]
            a=np.hstack([np.eye(2),-np.eye(2)])
            d=a@np.array([points[v] for v in keys])
            t2[s+" | "+t]=qstat(d,a@ci[np.ix_(sub,sub)]@a.T)
        d=b@matrix[0]; c=b@echo_cov@b.T
        if (s,t)==("O-E","O-K"):
            fx,cx=models["B:R2_fixed_record"]["registered"]
            d-=b@fx;c+=b@cx@b.T
        t3[s+" | "+t]={"Q":qstat(d,c),"delta":d.tolist()}
    findings["T2"]=t2;findings["T3"]=t3
    i,j=labels.index(member["U-K2"]),labels.index(member["U-D"])
    x=obs[:,i,3]-obs[:,j,3]
    findings["T6_pair"]={"Q":float(x[0]**2/x[1:].var(ddof=1)),"delta":float(x[0])}
    raw_tables={}
    for j,l in enumerate(labels):
        h,q=counts[l]
        raw_tables[l]={"member":truth[l]["member"],"tomogram_class":truth[l]["tomogram_class"],
                       "holdout":h.tolist(),"quadrature":q.tolist(),"readouts":obs[0,j].tolist(),
                       "n_missing_holdout":int(h[[2,5,6,7,8]].sum()),
                       "n_missing_quadrature":int(q[[2,5,6,7,8]].sum())}
    candidate=results["B:candidate"]
    r3=results["B:R3_real_part"]
    checks={"T1_matched_tomograms":max(findings["T1"].values())<=.003,
            "T2_phase_separations":min(t2.values())>=28.743713394064148,
            "T3_echo_pairs":min(t3[a+" | "+b]["Q"] for a,b in paired)>=28.743713394064148,
            "T3_orthogonal_null":t3["O-E | O-K"]["Q"]<=9.210340371976182,
            "T4_registered_echo":candidate["registered"]["inside"] and all(
                not test["registered"]["inside"] for key,test in results.items()
                if key.startswith(("B:R1","B:R2"))),
            "T5_quadrature":candidate["quadrature"]["inside"],
            "T6_real_part_rival":findings["T6_pair"]["Q"]>=25 and not r3["quadrature"]["inside"],
            "precision":candidate["registered"]["precision"] and candidate["quadrature"]["precision"]}
    args.output.write_text(json.dumps({"registered_checks":checks,"models":results,"threshold_inputs":findings,"tables":raw_tables},indent=2)+"\n")


if __name__=="__main__":
    main()
