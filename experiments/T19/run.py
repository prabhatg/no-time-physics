"""Independent cell calibration, exact prediction locks, and pulsed-Hamiltonian scores."""
import argparse
from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
import json
import os
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
ROOT = Path(__file__).resolve().parent
BASIS = "SAB"
FIELDS = ("Q_A", "Q_B", "p_S", "p_A", "p_B")


def save(path, rows):
    with path.open("w",newline="") as stream:
        wr=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def inputs():
    return json.loads((ROOT/"fixtures.json").read_text())


def calibration(contacts,out):
    # Exact specimen simulation in the (S,-i A,-i B) basis. The integer preparation
    # columns have squared norms 1 or 2. Only observable rows are returned to fit().
    rows=[]
    for material, design in contacts.items():
        c, d = F(design["cos"]), F(design["sin"])
        j=BASIS.index(material)
        k=3-j
        for label,active in (("source_reference",(1,0,1)),("other_column",(0,1,1)),
                             ("source_only",(1,0,0)),("spectator_only",(0,0,1))):
            s, t, ref = active
            norm=s*s+t*t+ref*ref
            amps=[F(0)]*3
            amps[0], amps[j], amps[k]=c*s-d*t,d*s+c*t,F(ref)
            rows.append(dict(material=material,preparation=label,
                Q_spect=2*amps[k]*amps[0]/norm,X_jspect=2*amps[j]*amps[k]/norm,
                Q_active=2*amps[j]*amps[0]/norm,p_S=amps[0]**2/norm,
                p_A=amps[1]**2/norm,p_B=amps[2]**2/norm))
    save(out/"calibration.csv",rows)


def fit(calibration_rows):
    result={}
    for name in "AB":
        cells={r["preparation"]:r for r in calibration_rows if r["material"]==name}
        ref=cells["source_reference"]
        c,d=F(ref["Q_spect"]),F(ref["X_jspect"])
        assert c*c+d*d==1
        other=cells["other_column"]
        assert (F(other["Q_spect"]),F(other["X_jspect"]))==(-d,c)
        assert F(cells["source_only"]["p_"+name])>0
        spectator="B" if name=="A" else "A"
        assert F(cells["spectator_only"]["p_"+spectator])==1
        result[name]=(c,d)
    return result


def lock_outputs(out):
    if (out/"lock.sha256").exists():
        raise ValueError("Use a fresh output directory to generate a lock")
    fixture=inputs()
    calibration(fixture["contacts"],out)
    measured=fit(read(out/"calibration.csv"))
    rows, matrices=[],[]
    for group in ("controls","held_out"):
        for word in fixture[group]:
            amp=[F(1),F(0),F(0)]
            for letter in word:
                c,d=measured[letter]
                j=BASIS.index(letter)
                s,t=amp[0],amp[j]
                amp[0],amp[j]=c*s-d*t,d*s+c*t
            s,a,b=amp
            rows.append(dict(group=group,word=word,n_A=word.count("A"),n_B=word.count("B"),
                s=s,a=a,b=b,Q_A=2*s*a,Q_B=2*s*b,X_A=0,X_B=0,p_S=s*s,p_A=a*a,p_B=b*b))
            assert s*s+a*a+b*b==1
            for i,ri in enumerate(BASIS):
                for j,rj in enumerate(BASIS):
                    value=amp[i]*amp[j]
                    imag=value*(int(i==0)-int(j==0))
                    real=value if (i==0)==(j==0) else F(0)
                    matrices.append(dict(group=group,word=word,row=ri,col=rj,real=real,imag=imag))
    save(out/"predictions.csv",rows)
    save(out/"predicted_density.csv",matrices)
    with (out/"lock.sha256").open("w") as f:
        for filename in ("calibration.csv","predictions.csv","predicted_density.csv"):
            f.write(hashlib.sha256((out/filename).read_bytes()).hexdigest()+"  "+filename+"\n")


def check_lock(path):
    for line in (path/"lock.sha256").read_text().splitlines():
        digest,name=line.split()
        if hashlib.sha256((path/name).read_bytes()).hexdigest()!=digest:
            raise ValueError(f"Frozen file differs: {name}")


def timed_word(word, design, alternate):
    """Pulse independent full position × internal Hamiltonians with ordinary time."""
    import numpy as np
    from scipy.linalg import expm
    size=3*(len(word)+1)
    psi=np.zeros(size,complex)
    psi[0]=1
    elapsed=0.
    for site,letter in enumerate(word):
        c,d=(float(F(design[letter][k])) for k in ("cos","sin"))
        angular_frequency=float(F(design[letter]["g"]))
        if alternate:
            angular_frequency*=2 if letter=="A" else .5
        duration=np.arctan2(d,c)/angular_frequency
        h=np.zeros((size,size),complex)
        s,j=3*site,3*site+BASIS.index(letter)
        h[s,j]=h[j,s]=angular_frequency
        psi=expm((-1j*duration)*h)@psi
        hop=np.zeros_like(h)
        freq=3. if alternate else 1.
        for mode in range(3):
            left,right=3*site+mode,3*(site+1)+mode
            hop[left,right]=hop[right,left]=freq
        hop_duration=np.pi/(2*freq)
        psi=expm((-1j*hop_duration)*hop)@psi
        elapsed+=duration+hop_duration
    chain=psi.reshape((-1,3))
    exit_state=chain[-1]
    return np.outer(exit_state,exit_state.conj()), chain.T@chain.conj(),elapsed


def counts_oracle(rows):
    from itertools import groupby
    groups=defaultdict(list)
    for r in rows:
        groups[(int(r["n_A"]),int(r["n_B"]))].append(r)
    oracle=[]
    for (na,nb),subset in sorted(groups.items()):
        for k in FIELDS:
            lo=min(subset,key=lambda r:F(r[k]))
            hi=max(subset,key=lambda r:F(r[k]))
            v,w=F(lo[k]),F(hi[k])
            oracle.append(dict(n_A=na,n_B=nb,words=len(subset),observable=k,
                low_word=lo["word"],high_word=hi["word"],low=v,high=w,
                optimal_prediction=(v+w)/2,minimax_error=(w-v)/2))
    return oracle


def plot(records,oracle,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"T19","svg.fonttype":"none"})
    rows=[r for r in records if r["n_A"]=="2" and r["n_B"]=="2"]
    fig,axs=plt.subplots(1,2,figsize=(9,3.7),sharey=True,layout="constrained")
    for ax,k in zip(axs,("Q_A","Q_B")):
        best=next(r for r in oracle if r["n_A"]==r["n_B"]==2 and r["observable"]==k)
        ax.axvline(float(best["optimal_prediction"]),ls="--",color=".45",label="Best count-only")
        ax.scatter([float(F(r[k])) for r in rows],range(len(rows)),s=50,label="Ordered prediction")
        ax.set(xlabel=k+" (dimensionless)",yticks=range(len(rows)),yticklabels=[r["word"] for r in rows])
        ax.legend(fontsize=8)
    axs[0].invert_yaxis()
    fig.savefig(out/"T19.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock,out):
    import numpy as np
    check_lock(lock)
    design=inputs()["contacts"]
    records=read(lock/"predictions.csv")
    exact=defaultdict(dict)
    for r in read(lock/"predicted_density.csv"):
        exact[r["word"]][(r["row"],r["col"])]=complex(float(F(r["real"])),float(F(r["imag"])))
    raw, scores, checks=[],[],[]
    def check(case,test,value,op,limit):
        ok=value < limit if op=="<" else value > limit if op==">" else value==limit
        checks.append(dict(case=case,test=test,value=value,relation=op,limit=limit,passed=int(ok)))
    metrics=[]
    for r in records:
        w=r["word"]
        density,total,elapsed=timed_word(w,design,False)
        alt,alt_total,alt_time=timed_word(w,design,True)
        wanted=np.array([[exact[w][i,j] for j in BASIS] for i in BASIS])
        m=density.trace().real
        obs=[-2*density[j,0].imag for j in (1,2)]+[density[j,j].real for j in range(3)]
        scores.append(dict(group=r["group"],word=w,exit_mass=m,elapsed=elapsed,alternate_elapsed=alt_time,
            **dict(zip(FIELDS,obs)),X_A=2*density[1,0].real,X_B=2*density[2,0].real))
        for i,i_name in enumerate(BASIS):
            for j,j_name in enumerate(BASIS):
                raw.append(dict(word=w,row=i_name,col=j_name,timed_real=density[i,j].real,
                    timed_imag=density[i,j].imag,alternate_real=alt[i,j].real,
                    alternate_imag=alt[i,j].imag,total_real=total[i,j].real,total_imag=total[i,j].imag))
        check(w,"terminal_mass",abs(m-1),"<",1e-10)
        check(w,"alternate_terminal_mass",abs(alt.trace().real-1),"<",1e-10)
        check(w,"timed_matrix_error",np.max(abs(wanted-density)),"<",1e-10)
        check(w,"alternate_matrix_difference",np.max(abs(alt-density)),"<",1e-10)
        check(w,"all_position_trace_error",max(np.max(abs(wanted-total)),np.max(abs(wanted-alt_total))),"<",1e-10)
        check(w,"observable_max_error",max(abs(x-float(F(r[k]))) for k,x in zip(FIELDS,obs)),"<",1e-10)
        if len(w)==1:
            active=BASIS.index(w)
            inactive=3-active
            check(w,"active_population",density[active,active].real,">",.01)
            check(w,"inactive_population_and_phase",max(abs(density[inactive,inactive]),2*abs(density[inactive,0])),"<",1e-10)
    oracle=counts_oracle(records)
    max_q=max(r["minimax_error"] for r in oracle if r["observable"] in ("Q_A","Q_B"))
    check("counts","best_joint_phase_error",max_q,">",F(1,40))
    both=[r for r in records if r["word"] in ("AB","BA")]
    check("counts","AB_BA_total_transfer_difference",abs(F(both[0]["p_S"])-F(both[1]["p_S"])),"=",0)
    save(out/"timed_readings.csv",scores)
    save(out/"timed_density.csv",raw)
    save(out/"count_oracle.csv",oracle)
    save(out/"checks.csv",checks)
    plot(records,oracle,out)
    if not all(r["passed"] for r in checks):
        raise RuntimeError("A frozen check failed; see checks.csv")


if __name__=="__main__":
    cmd=argparse.ArgumentParser(description=__doc__)
    modes=cmd.add_subparsers(dest="mode",required=True)
    modes.add_parser("predict").add_argument("--out",required=True,type=Path)
    scor=modes.add_parser("score")
    scor.add_argument("--lock",required=True,type=Path)
    scor.add_argument("--out",required=True,type=Path)
    args=cmd.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.mode=="predict":
        lock_outputs(args.out)
    else:
        score(args.lock,args.out)
