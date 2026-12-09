"""Agent A. Read only public optical calibrations and half-transits."""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parent
src=ROOT/"inputs/optical-records.json"
raw=src.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="dc58bbba7fb66a7298570c80996dd9558fbad96b"
families=json.loads(raw)["families"]
TIME_SD=0.0004
INDEX_SD=0.0005
PITCH=0.00031
RATIO=1.2
N=65536
ABS_TOL=0.016667

def weighted_rows(M):
    # Weighted least squares for two noisy estimates of the red-equivalent row.
    # Equal absolute errors on transit times imply this combination of u_red,u_blue.
    return (M[...,0,:]+RATIO*M[...,1,:])/(1+RATIO**2), M[...,2,:]

def coeffs(red,third):
    det=red[...,0]*third[...,1]-red[...,1]*third[...,0]
    a=(third[...,1]-third[...,0])/det
    b=(red[...,0]-red[...,1])/det
    return det,a,b

def bound(A,u,sdA):
    lo=np.max((u-5*TIME_SD)/np.max(A+5*sdA,axis=1))
    hi=np.min((u+5*TIME_SD)/np.min(A-5*sdA,axis=1))
    return [float(max(lo-PITCH/2,0)),float(hi+PITCH/2)]

def family(data,seed):
    names=[];benches=[];t=[];A=[]
    for bench,rec in sorted(data.items()):
        A.append(rec["calibrated_group_index"])
        for name,u in sorted(rec["half_transits"].items()):
            names.append(name);benches.append(bench);t.append(u)
    t=np.array(t);A=np.mean(A,axis=0);B=len(data)
    red,third=weighted_rows(A);det,_,_=coeffs(red,third)
    rng=np.random.default_rng(seed)
    # One campaign-common error per material and separate entry errors.
    # We pool six independent campaigns then use a single uncertain mean
    # matrix for every specimen of a family. No thickness prior is used.
    sf=INDEX_SD/np.sqrt(B)
    draws=A*(1+rng.normal(0,sf,(N,1,2))+rng.normal(0,sf,(N,3,2)))
    r,g=weighted_rows(draws);detdraw=r[:,0]*g[:,1]-r[:,1]*g[:,0]
    detsd=float(np.std(detdraw,ddof=1))
    identified=abs(det)>5*detsd
    sdA=np.sqrt(2)*sf*A
    out={"seed":seed,"order":names,"pooled_calibration":A.tolist(),"determinant":float(det),"determinant_SE":detsd,
         "rank_resolved":bool(identified),"specimens":{},"pairs":{}}
    if identified:
        _,fr,fg=coeffs(r,g)
        _,cr,cg=coeffs(red,third)
        tr=(t[:,0]+RATIO*t[:,1])/(1+RATIO**2);tg=t[:,2]
        nominal=cr*tr+cg*tg
        estimates=fr[:,None]*(tr+rng.normal(0,TIME_SD/np.sqrt(1+RATIO**2),(N,len(t))))+fg[:,None]*(tg+rng.normal(0,TIME_SD,(N,len(t))))
        # The actual stage counts have deterministic nearest-count rounding.
        # Treat its unknown sub-mark residual as uniform in the predictive covariance.
        estimates+=rng.uniform(-PITCH/2,PITCH/2,estimates.shape)
        cov=np.cov(estimates,rowvar=False,ddof=1);sd=np.sqrt(np.diag(cov))
        delta=estimates-nominal
        chol=np.linalg.cholesky(cov)
        q=np.sum(np.linalg.solve(chol,delta.T)**2,axis=0)
        out["full_family_covariance"]=cov.tolist()
        out["mc_joint_99_cutoff"]=float(np.quantile(q,.99))
        out["nominal_chi_square99_cutoff"]=73.6826
    else:
        out["full_family_covariance"]=None
    for i,name in enumerate(names):
        out["specimens"][name]={"bench":benches[i],"span":float(nominal[i]) if identified else None,
            "SE":float(sd[i]) if identified else None,
            "individual_precision_resolved":bool(identified and sd[i]<=ABS_TOL),
            "positive_span_bracket":bound(A,t[i],sdA),"missing_policy":"inconclusive if stage missing"}
    for bench in sorted(set(benches)):
        subset=[i for i,b in enumerate(benches) if b==bench]
        bench_resolved=bool(identified and np.max(sd[subset])<=ABS_TOL)
        for i in subset:
            rec=out["specimens"][names[i]]
            rec["bench_absolute_resolved"]=bench_resolved
            rec["absolute_action"]="call" if bench_resolved else "abstain"
        for i,j in itertools.combinations(subset,2):
            if identified:
                diff=float(nominal[j]-nominal[i])
                serr=float(np.sqrt(cov[i,i]+cov[j,j]-2*cov[i,j]))
                sign=1 if diff>=3*serr else -1 if diff<=-3*serr else 0
            else: diff=None;serr=None;sign=0
            out["pairs"][names[i]+"/"+names[j]]={"difference_second_minus_first":diff,"SE":serr,"sign":sign}
    return out

bundle={"owner":"Agent A","count_owner":"Agent B / PROBE-0002","algorithm":"Pooled same-family calibration with exact red/blue proportionality; inverse of two optical combinations",
        "seed_rule":"913170 plus family enumeration W,I,Z","numpy_version":np.__version__,"draws_per_family":N,
        "families":{k:family(families[k],913170+i) for i,k in enumerate(("W","I","Z"))}}
out=ROOT/"agent-a-spatial-forecast.json"
out.write_text(json.dumps(bundle,sort_keys=True,indent=1,allow_nan=False)+"\n")
for k,z in bundle["families"].items():
    print(k,"labels",len(z["order"]),"rank",z["rank_resolved"],"absolute calls",sum(r["absolute_action"]=="call" for r in z["specimens"].values()),
          "candidate pair signs",sum(r["sign"]!=0 for r in z["pairs"].values()),"of",len(z["pairs"]))
print("SHA256",hashlib.sha256(out.read_bytes()).hexdigest())
