"""Isolated port tomography, phase referencing and held-out network scoring at E=0."""
import argparse
import csv
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent
EYE=np.eye(3,dtype=complex)
WIRE=np.block([[0*EYE,EYE],[EYE,0*EYE]])


def fixtures():
    return json.loads((ROOT/"fixtures.json").read_text())


def save(path,rows):
    with path.open("w",newline="") as f:
        wr=csv.DictWriter(f,list(rows[0]),lineterminator="\n")
        wr.writeheader()
        for row in rows:
            wr.writerow({k:format(v,".17g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def load(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def design_gate(mat,fixture):
    c,s=[float(Fraction(j)) for j in fixture["gates"][mat]]
    return np.array([[c,-s,0],[s,c,0],[0,0,1]]) if mat=="A" else np.array([[c,0,-s],[0,1,0],[s,0,c]])


def states():
    for j in range(3):
        yield f"b{j}",EYE[:,j]
    for j in range(3):
        for k in range(j+1,3):
            yield f"x{j}{k}",(EYE[:,j]+EYE[:,k])/np.sqrt(2)
            yield f"y{j}{k}",(EYE[:,j]+1j*EYE[:,k])/np.sqrt(2)


def matrix_rows(prefix,x):
    return [dict(**prefix,i=i,j=j,real=x[i,j].real,imag=x[i,j].imag)
            for i in range(x.shape[0]) for j in range(x.shape[1])]


def panels(rows,keys,n):
    all_m={}
    for r in rows:
        p=tuple(r[k] for k in keys)
        m=all_m.setdefault(p,np.zeros((n,n),complex))
        m[int(r["i"]),int(r["j"])]=complex(float(r["real"]),float(r["imag"]))
    return all_m


def balanced(z,phase):
    # Two physical balanced couplers. Flux is per incident preparation before splitting.
    beam=np.array([[1,1],[1,-1]])/np.sqrt(2)
    outgoing=beam @ (np.array([z,phase]) * (beam @ np.array([1,0])))
    return abs(outgoing[0])**2,abs(outgoing[1])**2


def calibrate(folder,fixture):
    records,ref,standards=[],[],[]
    for z in (1+0j,1j):
        for label,phase in (("zero",1),("quarter",1j)):
            plus,minus=balanced(z,phase)
            standards.append(dict(standard_real=z.real,standard_imag=z.imag,phase=label,plus=plus,minus=minus))
    for world,materials in fixture["worlds"].items():
        for mat,v in materials.items():
            t=2j/(2j-v)
            r=v/(2j-v)
            gate=design_gate(mat,fixture)
            isolated=np.block([[r*EYE,t*gate.T],[t*gate,r*EYE]])
            for side in (0,1):
                for end in (0,1):
                    header=dict(world=world,material=mat,incident=side,output=end)
                    block=isolated[3*end:3*end+3,3*side:3*side+3]
                    for name,state in states():
                        amp=block@state
                        records.extend(matrix_rows(dict(**header,input=name),np.outer(amp,amp.conj())))
                    spectator=2 if mat=="A" else 1
                    z=block[spectator,spectator]
                    for phase,offset in (("zero",1),("quarter",1j)):
                        plus,minus=balanced(z,offset)
                        ref.append(dict(**header,phase=phase,plus=plus,minus=minus))
    save(folder/"weak.csv",records)
    save(folder/"interferometer.csv",ref)
    save(folder/"standards.csv",standards)


def fitted(folder):
    weak=panels(load(folder/"weak.csv"),("world","material","incident","output","input"),3)
    obs={(r["world"],r["material"],r["incident"],r["output"],r["phase"]):float(r["plus"])
         for r in load(folder/"interferometer.csv")}
    fits={}
    for w,mat,_,_,_ in weak:
        if (w,mat) in fits:
            continue
        sc=np.zeros((6,6),complex)
        spectator=2 if mat=="A" else 1
        for side in (0,1):
            for end in (0,1):
                key=w,mat,str(side),str(end)
                state=lambda label: weak[(*key,label)]
                intensity=state(f"b{spectator}").trace().real
                fit_phase=lambda label: (4*obs[(*key,label)]-1-intensity)/2
                z=complex(fit_phase("zero"),fit_phase("quarter"))
                block=np.zeros((3,3),complex)
                for j in range(3):
                    a,b=sorted((j,spectator))
                    if a==b:
                        outer=state(f"b{a}")
                    else:
                        diagonal=(state(f"b{a}")+state(f"b{b}"))/2
                        outer=(state(f"x{a}{b}")-diagonal)+1j*(state(f"y{a}{b}")-diagonal)
                        if j!=a:
                            outer=outer.conj().T
                    block[:,j]=outer[:,spectator]/z.conjugate()
                sc[3*end:3*end+3,3*side:3*side+3]=block
        fits[w,mat]=sc
    return fits


def cascade(s1,s2,forward,reverse):
    """Eliminate left and right travelling amplitudes inside one connector."""
    r1,t1r,t1,r1r=(s1[:3,:3],s1[:3,3:],s1[3:,:3],s1[3:,3:])
    r2,t2r,t2,r2r=(s2[:3,:3],s2[:3,3:],s2[3:,:3],s2[3:,3:])
    x=np.linalg.solve(EYE-r1r@reverse@r2@forward,np.hstack((t1,r1r@reverse@t2r)))
    back=r2@forward@x + np.hstack((0*EYE,t2r))
    return np.vstack((np.hstack((r1,0*EYE))+t1r@reverse@back,
                      t2@forward@x+np.hstack((0*EYE,r2r))))


def predict(out):
    if (out/"lock.sha256").exists():
        raise ValueError("Use a fresh output directory")
    fixture=fixtures()
    calibrate(out,fixture)
    fits=fitted(out)
    cell=[]
    for (world,mat),sc in fits.items():
        cell.extend(matrix_rows(dict(world=world,material=mat),sc))
    save(out/"calibrated_cells.csv",cell)
    predictions=[]
    # This loop consumes fitted blocks and graph spacings; the hidden potentials are unused.
    for world in sorted({w for w,m in fits}):
        for network,word,distances in fixture["networks"]:
            s=fits[world,word[0]] if word else WIRE
            for letter,d in zip(word[1:],distances):
                prop=(1j**d)*EYE
                s=cascade(s,fits[world,letter],prop,prop)
            predictions.extend(matrix_rows(dict(world=world,network=network),s))
    save(out/"forecast.csv",predictions)
    names=["weak.csv","interferometer.csv","standards.csv","calibrated_cells.csv","forecast.csv"]
    with (out/"lock.sha256").open("w") as dst:
        for name in names:
            dst.write(hashlib.sha256((out/name).read_bytes()).hexdigest()+"  "+name+"\n")


def direct(word,gaps,materials,fixture):
    """Solve stationary finite-site Schrödinger equations with exact outgoing lead boundaries."""
    centers=np.r_[0,np.cumsum(gaps,dtype=int)]
    # A last ordinary site carries the outgoing rotation after the final defect.
    n=int(centers[-1])+2
    h=np.zeros((3*n,3*n))
    bonds={}
    for site,mat in zip(centers,word):
        v=materials[mat]
        c,s=(float(Fraction(f)) for f in fixture["gates"][mat])
        index=1 if mat=="A" else 2
        rot=np.eye(3)
        rot[0,0]=rot[index,index]=c
        rot[index,0]=s
        rot[0,index]=-s
        bonds[int(site)]=rot
        h[3*site:3*site+3,3*site:3*site+3]=v*np.eye(3)
    for x in range(n-1):
        a,b=slice(3*x,3*x+3),slice(3*x+3,3*x+6)
        hop=-bonds.get(x,np.eye(3))
        h[b,a]=hop
        h[a,b]=hop.T
    eq=-h.astype(complex)
    eq[:3,:3]+=1j*EYE
    eq[-3:,-3:]+=1j*EYE
    drive=np.zeros((3*n,6),complex)
    drive[:3,:3]=2j*EYE
    drive[-3:,3:]=2j*EYE
    wave=np.linalg.solve(eq,drive)
    ext=np.vstack((wave[:3],wave[-3:]))-np.eye(6)
    # Both input and output on the right are referred back one free bond.
    shift=np.diag([1]*3+[-1j]*3)
    return shift@ext@shift


def gauge(s1,s2):
    # Each internal port transforms outgoing and incoming wave coordinates in the same way.
    u,v=1j,-1
    du=np.diag([1]*3+[u]*3)
    dv=np.diag([v]*3+[1]*3)
    prop=-EYE
    changed=cascade(du@s1@du.conj().T,dv@s2@dv.conj().T,
                    v*prop*u.conjugate(),u*prop*complex(v).conjugate())
    inconsistent=cascade(s1,s2,-prop,prop)
    return changed,inconsistent


def make_plot(rows,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"T24","svg.fonttype":"none"})
    cases=["primary","AB_short","BA_long","ABA","BAB","ABAB"]
    fig,ax=plt.subplots(figsize=(8.4,3.5),layout="constrained")
    names=[r["word"]+" / "+r["spacing"] for r in rows if r["world"]=="Wplus" and r["network"] in cases]
    for off,(world,color) in enumerate((("Wplus","#23517c"),("Wminus","#b5472b"))):
        by={r["network"]:r for r in rows if r["world"]==world}
        x=np.arange(len(cases))+(off-.5)*.17
        ax.scatter(x,[by[k]["T"] for k in cases],marker=("o","s")[off],s=45,color=color,
                   label="B potential "+("+J" if off==0 else "−J"))
    ax.set(xticks=range(len(cases)),xticklabels=names,ylim=(-.05,1.06),ylabel="Transmitted fraction",
           xlabel="Word / defect spacings (bonds)")
    ax.legend(fontsize=9)
    fig.savefig(out/"T24.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock,out):
    for line in (lock/"lock.sha256").read_text().splitlines():
        h,f=line.split()
        if hashlib.sha256((lock/f).read_bytes()).hexdigest()!=h:
            raise ValueError("Changed lock file "+f)
    fixture=fixtures()
    pred=panels(load(lock/"forecast.csv"),("world","network"),6)
    fits=panels(load(lock/"calibrated_cells.csv"),("world","material"),6)
    obs,raw,checks,ctrl=[],[],[],[]
    def check(case,kind,value,op,limit):
        hit=value < limit if op=="<" else value > limit
        checks.append(dict(case=case,test=kind,value=value,relation=op,limit=limit,passed=int(hit)))
    weak=panels(load(lock/"weak.csv"),("world","material","incident","output","input"),3)
    for key,rho in weak.items():
        if key[0]=="Wplus":
            check("/".join(key[1:]),"weak_map_difference",np.max(abs(rho-weak[("Wminus",*key[1:])])),"<",1e-11)
    for r in load(lock/"standards.csv"):
        z=complex(float(r["standard_real"]),float(r["standard_imag"]))
        ph=1 if r["phase"]=="zero" else 1j
        expected=(1+(z*complex(ph).conjugate()).real)/2
        check(f'{z}/{r["phase"]}',"reference_standard",max(abs(float(r["plus"])-expected),
                    abs(float(r["minus"])-(1-expected))),"<",1e-12)
    for world,materials in fixture["worlds"].items():
        for network,word,gaps in fixture["networks"]:
            s=direct(word,gaps,materials,fixture)
            key=world,network
            raw.extend(matrix_rows(dict(world=world,network=network),s))
            check("/".join(key),"full_forecast_error",np.max(abs(s-pred[key])),"<",1e-9)
            check("/".join(key),"unitarity",np.max(abs(s.conj().T@s-np.eye(6))),"<",1e-9)
            check("/".join(key),"reciprocity",np.max(abs(s-s.T)),"<",1e-9)
            if network in ("A_only","B_only"):
                check("/".join(key),"isolated_block_reconstruction",np.max(abs(s-fits[world,word])),"<",1e-9)
            transmitted=s[3:,0]*np.array([1,-1j,-1j])
            rho=np.outer(transmitted,transmitted.conj())
            t=rho.trace().real
            r=np.vdot(s[:3,0],s[:3,0]).real
            b=-2*rho[2,0].imag
            obs.append(dict(world=world,network=network,word=word,spacing=",".join(map(str,gaps)),
                  T=t,R=r,forecast_T=np.vdot(pred[key][3:,0],pred[key][3:,0]).real,
                  raw_Q_B=b,cond_Q_B=b/t if t>1e-14 else np.nan))
            if network=="primary":
                changed,wrong=gauge(fits[world,"A"],fits[world,"B"])
                err=np.max(abs(changed-pred[key]))
                check(world,"consistent_gauge",err,"<",1e-11)
                wrong_t=np.vdot(wrong[3:,0],wrong[3:,0]).real
                ctrl.append(dict(world=world,consistent_error=err,untransformed_T=t,
                                 inconsistent_T=wrong_t,inconsistent_delta_T=wrong_t-t))
    results={r["world"]:r["T"] for r in obs if r["network"]=="primary"}
    check("primary","blind_world_separation",abs(results["Wplus"]-results["Wminus"]),">",.2)
    save(out/"networks.csv",obs)
    save(out/"direct.csv",raw)
    save(out/"checks.csv",checks)
    save(out/"gauge.csv",ctrl)
    make_plot(obs,out)
    if not all(r["passed"] for r in checks):
        raise RuntimeError("A frozen check failed; see checks.csv")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    modes=parser.add_subparsers(dest="mode",required=True)
    modes.add_parser("predict").add_argument("--out",type=Path,required=True)
    scoring=modes.add_parser("score")
    scoring.add_argument("--lock",type=Path,required=True)
    scoring.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.mode=="predict": predict(args.out)
    else: score(args.lock,args.out)
