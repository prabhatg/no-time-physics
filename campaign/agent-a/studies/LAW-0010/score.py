"""Independent extractor, residual scorer and quasar-clustered transfer diagnostic."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text())
LABELS=list(D["models"])


def load_csv(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def as_field(table,key):
    return np.array([float(row[key]) for row in table]).reshape(-1,3)


def shape_features(lam,lum):
    return np.stack([np.ones_like(lam),lam,lum,lam*lum],axis=-1)


def refit(x,z,y,w,n_values):
    # Direct normal equations provide an independently implemented linear fit.
    x=x.reshape(-1,4)
    weights=w.ravel()
    rhs=np.stack([y.ravel()-n*z.ravel() for n in n_values],axis=-1)
    return np.linalg.solve(x.T@(weights[:,None]*x),x.T@(weights[:,None]*rhs))


def diagnostics(resid,high):
    # Models share all held objects and residuals. Only objects are exchangeable.
    mse=np.mean(resid**2,axis=(0,1))
    gradients=resid[high].mean(axis=(0,1))-resid[~high].mean(axis=(0,1))
    return mse,gradients


def main(raw):
    if hashlib.sha256(raw.read_bytes()).hexdigest()!=D["held_sha256"]:
        raise ValueError("held source digest mismatch")
    fore=json.loads((HERE/"forecasts.json").read_text())
    train=load_csv(HERE/"training.csv")
    held=load_csv(HERE/"held_covariates.csv")
    measurements=load_csv(raw)
    keys=[[r["object_id"],r["band"]] for r in measurements]
    if keys!=fore["keys"] or keys!=[[r["object_id"],r["band"]] for r in held]:
        raise ValueError("held source identity mismatch")
    for data,nobj in [(train,100),(held,90)]:
        if len(data)!=nobj*3 or any(len({r["object_id"] for r in data[i:i+3]})!=1 or
                    [r["band"] for r in data[i:i+3]]!=list("gri") for i in range(0,len(data),3)):
            raise ValueError("unresolved within-object band covariance")
    def coords(data):
        return (np.log10(as_field(data,"lambda_rest_angstrom"))-3.4,as_field(data,"log10_lbol")-46.,
                np.log10(1+as_field(data,"redshift")),as_field(data,"sigma_log10_lbol"))
    lam,lum,z,sig=coords(train)
    hlam,hlum,hz,hsig=coords(held)
    nvals=np.array(list(D["models"].values()))
    y=as_field(train,"log10_tau_days")
    measured=as_field(measurements,"log10_tau_days")
    gerr=(as_field(train,"sigma_lower")+as_field(train,"sigma_upper"))/2
    weights=1/(D["weight_floor_dex"]**2+gerr**2)
    pred=np.stack([fore["predictions"][name]["log10_observer_days"] for name in LABELS],axis=-1).reshape(90,3,-1)
    reconstructed=shape_features(hlam,hlum)@refit(shape_features(lam,lum),z,y,weights,nvals)+hz[:,:,None]*nvals
    discrepancy=float(np.abs(pred-reconstructed).max())
    if discrepancy>1e-9:
        raise RuntimeError("central forecast reconstruction failed")
    high=(10**hz[:,0]-1)>fore["training_median_redshift"]
    residual=measured[:,:,None]-pred
    mse,grad=diagnostics(residual,high)
    draws=D["bootstrap_draws"]
    rng=np.random.Generator(np.random.PCG64(D["bootstrap_seed"]))
    b_mse,b_grad=np.empty((draws,len(LABELS))),np.empty((draws,len(LABELS)))
    for i in range(draws):
        # Surveyed sigma_L belongs to the source and its three bands share each draw.
        lt=lum+rng.normal(size=(100,1))*sig
        lh=hlum+rng.normal(size=(90,1))*hsig
        it=rng.integers(0,100,size=100)
        ih=rng.integers(0,90,size=90)
        nv=nvals.copy()
        nv[LABELS.index("DES_transfer")]+=rng.normal(0,np.hypot(D["DES_stat_sd"],D["DES_sys_sd"]))
        betas=refit(shape_features(lam[it],lt[it]),z[it],y[it],weights[it],nv)
        local=shape_features(hlam[ih],lh[ih])@betas+hz[ih,:,None]*nv
        b_mse[i],b_grad[i]=diagnostics(measured[ih,:,None]-local,high[ih])
    anchor=LABELS.index("DES_transfer")
    stats={}
    for j,lab in enumerate(LABELS):
        delta=b_mse[:,j]-b_mse[:,anchor]
        stats[lab]={"mse_dex2":float(mse[j]),"rms_dex":float(np.sqrt(mse[j])),
            "mse_minus_DES_dex2":float(mse[j]-mse[anchor]),
            "paired_99pct_bootstrap_interval":np.quantile(delta,[.005,.995]).tolist(),
            "high_minus_low_residual_dex":float(grad[j]),
            "gradient_95pct_bootstrap_interval":np.quantile(b_grad[:,j],[.025,.975]).tolist()}
    ci=stats["static"]["paired_99pct_bootstrap_interval"]
    verdict="DES_transfer preferred" if ci[0]>0 else "static preferred" if ci[1]<0 else "both survive paired criterion"
    return {"models":stats,"primary_paired_verdict":verdict,"independent_reconstruction_max_abs_dex":discrepancy,
            "objects":{"calibration":100,"held":90,"held_high":int(high.sum()),"held_low":int((~high).sum())},
            "missing_held_of_270":0,"reported_median_dex_errors":[float(np.median(as_field(measurements,k))) for k in ("sigma_lower","sigma_upper")],
            "object_predictions_residuals":[{"object_id":r["object_id"],"band":r["band"],
                "observation":float(measured.flat[i]),"residual_dex":dict(zip(LABELS,residual.reshape(-1,4)[i].tolist(),strict=True))}
                for i,r in enumerate(held)]}


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--measurements",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args()
    a.out.write_text(json.dumps(main(a.measurements),indent=2,allow_nan=False)+"\n")
