"""Agent A independent implementation of B's frozen estimator, denominators, and score."""
import argparse,json
from pathlib import Path
import numpy as np

def unfold(c,response):
    f=c/c.sum(axis=-1,keepdims=True)
    # Broadcasted SVD OLS, then normal equations for the three frozen IRLS updates.
    pinv=np.linalg.pinv(response)
    truth=(pinv@f[...,None])[...,0]
    for _ in range(3):
        fitted=np.maximum((response@truth[...,None])[...,0],.5/c.sum(axis=-1,keepdims=True))
        rt=response.swapaxes(-1,-2)
        Wresponse=response/fitted[..., :,None]
        A=rt@Wresponse
        b=rt@(f/fitted)[...,None]
        truth=np.linalg.solve(A,b)[...,0]
    return truth

def score(outcomes,forecast,raw,derived,npz,design):
    labels=sorted(raw["settings"])
    d=np.load(npz)
    R0=np.array(derived["response_matrix_recorded_by_latent"])
    R=np.concatenate([R0[None,:,:],d["response"]])[:,None,None,:,:]
    counts=np.array([[outcomes["settings"][label][t] for t in ["holdout_counts_by_switch","quadrature_counts_by_switch"]] for label in labels]).sum(axis=2)
    n=counts.sum(axis=-1)
    read_counts=np.array([[raw["settings"][label]["issued"],raw["settings"][label]["quadrature_issued"]] for label in labels])
    if np.any(n!=read_counts):raise ValueError("Issued ledger mismatch")
    rng=np.random.Generator(np.random.PCG64(design["bootstrap"]["score_seed"]))
    B=len(R)-1
    sim=np.zeros((B+1,*counts.shape))
    sim[0]=counts
    prob=counts/n[...,None]
    for b in range(1,B+1):
        for j in range(len(labels)):
            for k in range(2):
                sim[b,j,k]=rng.multinomial(n[j,k],prob[j,k])
    truth=unfold(sim,R)
    dark=truth[...,1]+truth[...,3]
    recoil=truth[...,2]+truth[...,3]
    both=truth[...,3]
    obs=np.stack([dark[:,:,0],recoil[:,:,0],both[:,:,0],dark[:,:,1]],axis=2)
    file_outputs={}
    for name,doc in forecast.items():
        out={}
        for cols,fields,key in [([0,1],["dark","one_recoil"],"covariance"),([3],["dark_quadrature"],"covariance_quadrature")]:
            xs=obs[:,:,cols].reshape(B+1,-1)
            mean=np.array([doc["settings"][lab][field] for lab in labels for field in fields])
            target=[lab+":"+field for lab in labels for field in fields]
            ids=[doc[key]["order"].index(k) for k in target]
            cf=np.array(doc[key]["matrix"])[np.ix_(ids,ids)]
            cov=np.cov(xs[1:],rowvar=False)+cf
            residual=xs[0]-mean
            Q=float(residual@np.linalg.solve(cov,residual))
            out[key]={"Q":Q,"largest_combined_se":float(np.sqrt(np.diag(cov)).max())}
        out["max_abs_coincidence_error"]=float(np.max(np.abs(obs[0,:,2]-[doc["settings"][lab]["dark_and_one"] for lab in labels])))
        file_outputs[name]=out
    return {"models":file_outputs,"observed":dict(zip(labels,obs[0].tolist(),strict=True)),
            "issued_register_total":int(n[:,0].sum()),"issued_quadrature_total":int(n[:,1].sum()),
            "any_missing_by_label":dict(zip(labels,((counts[:,0,2]+counts[:,0,5]+counts[:,0,6:].sum(axis=1))/n[:,0]).tolist(),strict=True))}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for arg in ["outcomes","design","out","predictions_dir","forecasts"]:p.add_argument("--"+arg,type=Path,required=True,nargs="+" if arg=="forecasts" else None)
    a=p.parse_args()
    J=lambda f:json.loads(f.read_text())
    models={f.stem:J(f) for f in a.forecasts}
    ret=score(J(a.outcomes),models,J(a.predictions_dir/"raw-counts.json"),J(a.predictions_dir/"derived-inputs.json"),a.predictions_dir/"derived-draws.npz",J(a.design))
    a.out.write_text(json.dumps(ret,indent=2,allow_nan=False)+"\n")
