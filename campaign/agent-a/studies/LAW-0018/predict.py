"""Reduced signed-phase forecast; no tensor propagator or holdout table imports."""
import argparse,json
from pathlib import Path
import numpy as np
BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())
CAL=json.loads((BASE/"calibration.json").read_text())
NAMES=list(CAL["counts"])
CASES=D["cases"]
BLOCKS=D["block_order"]
READERS=["port","recoil","ramsey"]
MODELS=["retained_field","fresh_field","independent_instruments"]
CHANNELS=["dark","one_recoil","dark_and_one","ramsey_plus","dark_and_ramsey","one_and_ramsey"]
MASKS=[(0,),(1,),(0,1),(2,),(0,2),(1,2)]


def calibration(p):
    values=dict(zip(NAMES,p,strict=True))
    def phase(key):
        return float(np.arctan2(2*values[key+"_y"]-1,2*values[key+"_x"]-1))
    rotations=np.array([[phase(state+"_"+sign) for sign in ("positive","negative")] for state in ("minus","plus")])
    return {"p":values["field_plus"],"q":values["probe_down"],"angles":rotations,
            "alpha":phase("uniform_ramsey")/phase("uniform_label"),
            "miss":np.array([values["missing_"+k] for k in READERS]),
            "flip":np.array([values["flip_"+k] for k in READERS])}


def nominal():
    ang=np.array([D["source_phase_if_minus_rad"],D["source_phase_if_plus_rad"]])
    return {"p":D["source_plus_probability"],"q":np.sin(D["nominal_probe_angle"]/2)**2,
            "angles":np.stack([ang,-ang],axis=1),"alpha":D["ramsey_susceptibility_ratio"],
            "miss":np.array(D["miss_probabilities"]),"flip":np.array(D["symmetric_flip_given_return"])}


def weights(model,c,v):
    p=1. if c["prepare"]=="plus" else v["p"]
    choices=np.array([1-p,p])
    reroll=c["swap"] or (model=="fresh_field" and all(c["pulses"]))
    return np.outer(choices,choices) if reroll else np.diag(choices)


def joint(model,c,block,v):
    w=weights(model,c,v)
    offset=block.startswith("EQ")
    ram_y=block.endswith("RY")
    C=v["q"]*4/9
    joint=np.zeros((2,2,2))
    for i,j in np.ndindex(2,2):
        phi=sum(abs(t)*v["angles"][s,int(t<0)] for t,s in zip(c["pulses"],[i,j]))
        kappa=np.exp(1j*phi)
        dark=(.5+C*kappa.imag) if offset else C*(1-kappa.real)
        recoil=(2*C/9)*(1-kappa.real)
        half=recoil/2
        echo=np.array([[1-dark-half,half],[dark-half,half]])
        ram=np.exp(1j*v["alpha"]*phi)
        rplus=(1+(ram.imag if ram_y else ram.real))/2
        joint+=w[i,j]*echo[:,:,None]*np.array([1-rplus,rplus])
    if model=="independent_instruments":
        joint=joint.sum(axis=2)[:,:,None]*joint.sum(axis=(0,1))[None,None,:]
    return joint


def detector(miss,flip):
    return np.array([[(1-miss)*(1-flip),(1-miss)*flip,miss],[(1-miss)*flip,(1-miss)*(1-flip),miss]])


def electrical(latent,v):
    response=[detector(m,f) for m,f in zip(v["miss"],v["flip"])]
    return np.einsum("abc,ai,bj,ck->ijk",latent,*response,optimize=True)


def read_matrix(v):
    bits=[np.array([-f,1-f,0])/((1-m)*(1-2*f)) for m,f in zip(v["miss"],v["flip"])]
    coeff=[]
    for mask in MASKS:
        a=[bits[i] if i in mask else np.ones(3) for i in range(3)]
        coeff.append(np.einsum("i,j,k->ijk",*a).ravel())
    return np.stack(coeff)


def predict_one(model,v,reader=None):
    if reader is None: reader=read_matrix(v)
    bundle={}
    for name,c in CASES.items():
        w=weights(model,c,v)
        blocks={}
        for b in BLOCKS:
            latent=joint(model,c,b,v)
            recorded=electrical(latent,v)
            f=reader@recorded.ravel()
            blocks[b]={"latent":latent.tolist(),"recorded":recorded.tolist(),"readings":dict(zip(CHANNELS,f.tolist(),strict=True))}
        bundle[name]={"blocks":blocks,"swap_energy_negative_zero_positive":[float(w[1,0]),float(w.trace()),float(w[0,1])]}
    return bundle


def principal(x):
    return np.array([x[case]["blocks"][block]["readings"][chan] for case,block,chan in D["primary_coordinates"]])


def compute():
    p=np.array(list(CAL["counts"].values()))/CAL["cohort_n"]
    v=calibration(p)
    A=read_matrix(v)
    out={}
    for model in MODELS:
        table=predict_one(model,v)
        central=principal(table)
        # Apply the fixed central electrical inverse to perturbed physical/readout predictions.
        # This includes the shared response uncertainty once in the residual.
        def primary_at(vv):
            cache={}
            for cas,b,channel in D["primary_coordinates"]:
                if (cas,b) not in cache:
                    truth=joint(model,CASES[cas],b,vv)
                    cache[cas,b]=A@electrical(truth,vv).ravel()
            return np.array([cache[cas,b][CHANNELS.index(ch)] for cas,b,ch in D["primary_coordinates"]])
        h=1e-6
        J=np.stack([(primary_at(calibration(p+e*h))-primary_at(calibration(p-e*h)))/(2*h) for e in np.eye(len(p))],axis=1)
        sys=(J*(p*(1-p)/CAL["cohort_n"]))@J.T
        cov=sys.copy()
        for i,(cas,b,ch) in enumerate(D["primary_coordinates"]):
            pr=np.ravel(table[cas]["blocks"][b]["recorded"])
            for j,(cas2,b2,ch2) in enumerate(D["primary_coordinates"]):
                if (cas,b)!=(cas2,b2):continue
                a,t=A[CHANNELS.index(ch)],A[CHANNELS.index(ch2)]
                cov[i,j]+=(pr@(a*t)-(pr@a)*(pr@t))/D["issued_per_block"]
        out[model]={"cases":table,"center":central.tolist(),"total_covariance":cov.tolist(),
                    "shared_calibration_covariance":sys.tolist(),"standard_errors":np.sqrt(np.diag(cov)).tolist()}
    return {"calibration":{"field_plus":float(v["p"]),"down":float(v["q"]),"phase_minus_plus_by_polarity":v["angles"].tolist(),
                           "ramsey_ratio":float(v["alpha"]),"miss":v["miss"].tolist(),"flip":v["flip"].tolist()},
            "primary_coordinates":D["primary_coordinates"],"score_weights":A.tolist(),"channels":CHANNELS,
            "models":out,"nominal_candidate":{k:{"blocks":{b:{"latent":joint("retained_field",c,b,nominal()).tolist()} for b in BLOCKS}}
                                              for k,c in CASES.items()}}


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True)
    p.parse_args().out.write_text(json.dumps(compute(),indent=1,allow_nan=False)+"\n")
