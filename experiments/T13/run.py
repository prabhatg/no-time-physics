"""Select a matched triple on two routes, then score the locked pair."""
import argparse
import csv
import hashlib
from functools import lru_cache
from itertools import combinations
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
import numpy as np
from scipy.linalg import eigh, expm
from scipy.optimize import least_squares
from scipy.sparse.linalg import expm_multiply

from apparatus import dense_model, sparse_model


LENGTH = 32
GATE = 16
ROOT = Path(__file__).resolve().parent


def save(path, columns, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(x, ".17g") if isinstance(x, (float, np.floating)) else x
                             for k, x in row.items()})


def sector(upper, lower, weights, connected=True):
    h, first = dense_model(upper, lower, weights, LENGTH, connected=connected)
    energies, basis = eigh(h)
    psi = basis @ (np.exp(-1j * energies * GATE) * basis[0].conj())
    return psi, psi.reshape((-1, 3))[first:]


def calibrate(out):
    rows, rates = [], {}
    for name, exchange in (("A", 2/3), ("B", 1.)):
        samples = []
        for u in (0., .25, .5):
            state = expm((-1j*u)*np.array([[0., exchange], [exchange, 0.]]))[:, 0]
            coherence = state[1]*state[0].conj()
            samples.append((u, -2*coherence.imag, 2*coherence.real, abs(state[1])**2))
        g = np.arcsin(samples[1][1]) / (2*samples[1][0])
        rates[name] = g
        for u, q, x, pop in samples:
            rows.append(dict(probe=name, u=u, Q=q, X=x, population=pop, fit_rate=g,
                             rest_fit_residual=q-np.sin(2*g*u)))
    save(out/"calibration.csv", list(rows[0]), rows)
    return rates


FAMILIES = (("AB.", "BA."), (".AB", "B.A"), ("A.B", ".AB"), ("BA.", ".BA"),
            (".BA", "A.B"), ("B.A", "AB."), ("AB.", ".AB"), ("BA.", "B.A"))
STARTS = ((.85,1.15,.90,1.15,.85,1.10), (1.2,.7,1.3,.75,1.3,.8), (1,1,1,1,1,1))
PARAMETERS = ("a1","b1","c1","a2","b2","c2")


@lru_cache(maxsize=4096)
def triple(upper, lower, weights):
    _, chain = sector(upper, lower, weights)
    m = np.vdot(chain, chain).real
    a = chain[:, 1]
    return np.array([-2*np.vdot(chain[:, 0],a).imag/m, np.vdot(a,a).real/m, m])


def admissible(x, t1, t2):
    return (np.max(abs(t1-t2)) <= 1e-10 and np.all(x >= .46) and np.all(x <= 1.79)
            and all(.04 <= t[0] <= .8 and .05 <= t[1] <= .9 and t[2] >= .1 for t in (t1,t2)))


def jacobian(residual, x):
    h = 1e-5
    cols = []
    for i in range(6):
        step = np.zeros(6)
        step[i] = h
        cols.append((residual(x+step) - residual(x-step))/(2*h))
    return np.stack(cols,axis=1)


def solve_pair(out, rates, attempts, trace):
    for (i,r1),(j,r2) in combinations(enumerate(FAMILIES),2):
        for sidx,start in enumerate(STARTS,1):
            step = "optimizer"
            def observe(x):
                return triple(*r1,tuple(x[:3])), triple(*r2,tuple(x[3:]))

            def residual(x):
                first, second = observe(x)
                diff = first-second
                trace.append(dict(family1=i+1,family2=j+1,start=sidx,step=step,
                    **dict(zip(PARAMETERS,x)), Q_A1=first[0],p_A1=first[1],m1=first[2],
                    Q_A2=second[0],p_A2=second[1],m2=second[2],
                    delta_Q_A=diff[0],delta_p_A=diff[1],delta_m=diff[2]))
                return diff

            fit = least_squares(residual, np.array(start), bounds=(.45,1.8), method="trf",
                              jac="2-point",tr_solver="exact",x_scale=1.,
                              ftol=1e-13,xtol=1e-13,gtol=1e-13,max_nfev=240)
            x = fit.x.copy()
            first, second = observe(x)
            keep = admissible(x,first,second)
            attempts.append(dict(family1=i+1,upper1=r1[0],lower1=r1[1],family2=j+1,upper2=r2[0],
                lower2=r2[1],start=sidx, status=fit.status,termination=fit.message,
                nfev=fit.nfev, cost=fit.cost, raw_max_mismatch=np.max(abs(first-second)),
                eligible=int(keep),**dict(zip(PARAMETERS,x))))
            if not keep:
                continue
            for _ in range(4):
                d = first-second
                if max(abs(d)) <= 3e-15:
                    break
                step = "jacobian"
                J = jacobian(residual,x)
                cols = max(combinations(range(6),3),key=lambda c: abs(np.linalg.det(J[:,c])))
                new = x.copy()
                new[list(cols)] -= np.linalg.solve(J[:,cols],d)
                if not np.all((new>=.46)&(new<=1.79)):
                    break
                step = "newton"
                proposal = residual(new)
                if max(abs(proposal)) >= max(abs(d)):
                    break
                x = new
                first, second = observe(x)
            if not admissible(x,first,second):
                continue
            step = "locked_jacobian"
            J = jacobian(residual,x)
            save(out/"jacobian.csv",["observable",*PARAMETERS],
                 [dict(observable=name,**dict(zip(PARAMETERS,row)))
                  for name,row in zip(("Q_A1-Q_A2","p_A1-p_A2","m1-m2"),J)])
            rows=[]
            for route,(upper,lower),weights,t in (("R1",r1,x[:3],first),("R2",r2,x[3:],second)):
                u = np.arcsin(t[0])/(2*rates["A"])
                rows.append(dict(route=route,upper=upper,lower=lower,a=weights[0],b=weights[1],
                    c=weights[2],Q_A=t[0],p_A=t[1],mass=t[2],inferred_u=u,
                    predicted_Q_B=np.sin(2*rates["B"]*u)))
            return rows
    return []


def select(out):
    lock = out/"locked.csv"
    if lock.exists():
        raise ValueError("Use an output directory without a previous lock.")
    rates = calibrate(out)
    trace, attempts = [], []
    rows = solve_pair(out,rates,attempts,trace)
    save(out/"selection_A_only.csv",list(trace[0]),trace)
    save(out/"attempts.csv",list(attempts[0]),attempts)
    cols = "route upper lower a b c Q_A p_A mass inferred_u predicted_Q_B".split()
    save(lock,cols,rows)
    (out/"lock.sha256").write_text(hashlib.sha256(lock.read_bytes()).hexdigest()+"  locked.csv\n")
    if not rows:
        raise RuntimeError("No qualifying triple match within the frozen bank")


def score(lock,out):
    expected=(lock.parent/"lock.sha256").read_text().split()[0]
    if hashlib.sha256(lock.read_bytes()).hexdigest()!=expected:
        raise ValueError("Lock digest mismatch.")
    with lock.open() as src:
        routes=list(csv.DictReader(src))
    if [r["route"] for r in routes] != ["R1","R2"]:
        raise ValueError("Scoring requires two locked routes")
    rows, mats, dist, primary, controls = [],[],[],[],[]
    def test(dest,case,name,value,op,limit):
        fn={"<=":np.less_equal,">=":np.greater_equal,">":np.greater,"<":np.less}
        dest.append(dict(case=case,test=name,value=value,relation=op,limit=limit,
                         passed=int(fn[op](value,limit))))

    for r in routes:
        route,upper,lower=(r[k] for k in ("route","upper","lower"))
        weights=tuple(float(r[k]) for k in "abc")
        psi,chain=sector(upper,lower,weights)
        sparse=sparse_model(upper,lower,weights,LENGTH)
        launch=np.zeros(len(psi),complex)
        launch[0]=1
        indy=expm_multiply((-1j*GATE)*sparse,launch,traceA=0.)
        ch2=indy.reshape((-1,3))[-LENGTH:]
        d=chain.T@chain.conj()
        d2=ch2.T@ch2.conj()
        m=d.trace().real
        rho=d/m
        row=dict(route=route,upper=upper,lower=lower,**dict(zip("abc",weights)),mass=m,
                 p_S=rho[0,0].real)
        for idx,j in enumerate("AB",1):
            q=-2*rho[idx,0].imag
            x=2*rho[idx,0].real
            row.update({f"Q_{j}":q,f"X_{j}":x,f"p_{j}":rho[idx,idx].real})
            spectator=3-idx
            for basis,value in (("Q",q),("X",x)):
                # Direct projectors for the ± eigenstates, plus spectator probability.
                eig_plus=np.zeros(3,complex)
                eig_plus[0]=1/np.sqrt(2)
                eig_plus[idx]=(-1j if basis=="Q" else 1)/np.sqrt(2)
                eig_minus=eig_plus.copy()
                eig_minus[idx]*=-1
                plus=np.vdot(eig_plus,rho@eig_plus).real
                minus=np.vdot(eig_minus,rho@eig_minus).real
                zero=rho[spectator,spectator].real
                dist.append(dict(route=route,probe=j,analyzer=basis,p_plus=plus,p_zero=zero,p_minus=minus))
                tag=f"{route}_{basis}_{j}"
                test(controls,tag,"analyzer_sum_error",abs(plus+zero+minus-1),"<=",1e-9)
                test(controls,tag,"analyzer_mean_error",abs(plus-minus-value),"<=",1e-9)
                test(controls,tag,"analyzer_minimum",min(plus,zero,minus),">=",-1e-10)
        row["predicted_Q_B"]=float(r["predicted_Q_B"])
        row["B_error"]=row["Q_B"]-row["predicted_Q_B"]
        rows.append(row)
        for i,si in enumerate("SAB"):
            for j,sj in enumerate("SAB"):
                mats.append(dict(route=route,row=si,col=sj,real=d[i,j].real,imag=d[i,j].imag,
                                 sparse_real=d2[i,j].real,sparse_imag=d2[i,j].imag))
        test(controls,route,"sparse_vector_error",max(abs(psi-indy)),"<=",1e-9)
        test(controls,route,"sparse_matrix_error",np.max(abs(d-d2)),"<=",1e-9)
        test(controls,route,"norm_squared_error",abs(np.vdot(psi,psi).real-1),"<=",1e-9)
        test(controls,route,"conditional_trace_error",abs(rho.trace()-1),"<=",1e-9)
        test(controls,route,"raw_matrix_min_eigenvalue",np.linalg.eigvalsh(d).min(),">=",-1e-10)
        test(primary,route,"guarded_couplings",int(all(.46<=w<=1.79 for w in weights)),">=",1)
        test(primary,route,"A_phase_in_range",int(.04<=row["Q_A"]<=.8),">=",1)
        test(primary,route,"A_population_in_range",int(.05<=row["p_A"]<=.9),">=",1)
        test(primary,route,"mass",m,">=",.10)
    mismatch=max(abs(rows[0][k]-rows[1][k]) for k in ("Q_A","p_A","mass"))
    test(primary,"pair","max_triple_mismatch",mismatch,"<=",1e-10)
    test(primary,"pair","B_gap",abs(rows[0]["Q_B"]-rows[1]["Q_B"]),">",.02)
    weights=tuple(float(routes[0][k]) for k in "abc")
    _,blk=sector("...","...",weights)
    d=blk.T@blk.conj()
    test(controls,"blank","mass",d.trace().real,">",.01)
    rho=d/d.trace().real
    test(controls,"blank","max_probe_observable",max(max(abs(2*rho[i,0].imag),
         abs(2*rho[i,0].real),abs(rho[i,i].real)) for i in (1,2)),"<=",1e-9)
    _,det=sector("...","...",weights,connected=False)
    test(controls,"detached","mass",np.vdot(det,det).real,"<",1e-12)
    with (lock.parent/"calibration.csv").open() as src:
        for row in csv.DictReader(src):
            tag=f'rest_{row["probe"]}_{row["u"]}'
            test(controls,tag,"Q_fit_error",abs(float(row["rest_fit_residual"])),"<=",1e-9)
            if float(row["u"])>0:
                test(controls,tag,"positive_Q",float(row["Q"]),">",0.)
    for name,data in (("readings",rows),("density",mats),("analyzers",dist),
                      ("primary",primary),("checks",controls)):
        save(out/(name+".csv"),list(data[0]),data)
    draw(rows,out)
    if not all(r["passed"] for r in controls):
        raise RuntimeError("Control failure. See checks.csv.")
    print("Primary checks passed",sum(r["passed"] for r in primary),"of",len(primary))


def draw(rows,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"T13","svg.fonttype":"none"})
    fig,axes=plt.subplots(1,2,figsize=(9.5,3.1),layout="constrained")
    for ax,fields,labels in ((axes[0],("Q_A","p_A","mass"),("A phase","A population","Acceptance")),
                             (axes[1],("Q_B","predicted_Q_B"),("B phase","B predicted from A"))):
        for n,r in enumerate(rows):
            ax.scatter([r[k] for k in fields],np.arange(len(fields))+.06*(2*n-1),
                       s=48,marker=("o","x")[n],label=r["route"])
        ax.set(yticks=np.arange(len(fields)),yticklabels=labels,xlabel="Dimensionless reading")
        ax.set_ylim(len(fields)-.55,-.45)
        ax.legend(fontsize=8)
    fig.savefig(out/"T13.svg",metadata={"Date":None})
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    sub.add_parser("select").add_argument("--out",type=Path,required=True)
    cmd=sub.add_parser("score")
    cmd.add_argument("--lock",type=Path,required=True)
    cmd.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.mode=="select":
        select(args.out)
    else:
        score(args.lock,args.out)
