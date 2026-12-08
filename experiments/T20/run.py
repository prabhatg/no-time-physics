"""Score a frozen fraction-valued forecast against the independent full circuit."""
import argparse
import csv
import hashlib
import os
from fractions import Fraction
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from evaluate import circuit, material, rotation

HERE = Path(__file__).resolve().parent


def save(path, rows):
    with path.open("w",newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,".16g") if isinstance(v,(float,np.floating)) else v
                             for k,v in row.items()})


def plot(out, rows):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"] = "T20"
    import matplotlib.pyplot as plt
    fig,(prob,q) = plt.subplots(1,2,figsize=(8.4,3.8),layout="constrained")
    for axis,field,alt,title in [(prob,"P","mix_P","Probability of reaching +"),
                                (q,"Q_B","mix_QB","B reading at +")]:
        for marker,color,label in (("off","#114c77","Marker off"),
                                   ("unread","#b75e23","Marker written, unread")):
            r=[x for x in rows if x['case']=='unequal' and x['port']=='+' and x['marker']==marker]
            axis.plot([x['k'] for x in r],[x[field] for x in r],"o-",color=color,label=label)
        axis.plot([x['k'] for x in r],[x[alt] for x in r],"k:",label="Classical mixture")
        axis.set(xticks=range(5),xlabel="Phase-plate count on lower path",ylabel=title)
        axis.grid(axis="y",alpha=.2)
    q.legend(fontsize=8,frameon=False)
    fig.savefig(out/"T20_interference.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock, out):
    out.mkdir(exist_ok=True,parents=True)
    for line in (lock/"lock.sha256").read_text().splitlines():
        sha,name=line.split()
        if hashlib.sha256((lock/name).read_bytes()).hexdigest()!=sha:
            raise ValueError("Frozen input hash mismatch "+name)
    with (lock/"forecast.csv").open() as inp:
        forecasts=list(csv.DictReader(inp))
    if len(forecasts)!=160:
        raise ValueError("Expected 160 prespecified route/port/marker settings.")
    with (lock/"calibration.csv").open() as inp:
        calibrations={r['calibration']:r for r in csv.DictReader(inp)}
    rows, densities, tests=[],[],[]
    cache, checked = {},{}
    def test(scope,name,value,op,limit):
        passed = value < limit if op=="<" else value > limit
        tests.append(dict(scope=scope,test=name,value=value,relation=op,limit=limit,passed=int(passed)))

    for j,i in (("A",1),("B",2)):
        psi=rotation(j)[:,0]
        observed=(abs(psi[i])**2,-2*(psi[i]*psi[0].conj()).imag)
        predicted=[float(Fraction(calibrations[j][f])) for f in ('population','signed_Q')]
        test(j,"independent_rest_bench",max(abs(np.array(predicted)-observed)),"<",1e-11)
    for key,phase in (("empty_real",0.),("empty_minus_quarter",-np.pi/2)):
        port=circuit("","",1,False,phase)[0]
        p_plus=np.vdot(port,port).real
        test(key,"independent_plate_bench",abs(p_plus-float(Fraction(calibrations[key]['P_plus']))),"<",1e-11)
    for f in forecasts:
        case,upper,lower,k,port,marker=(f[key] for key in ('case','upper','lower','k','port','marker'))
        k=int(k)
        cachekey=(upper,lower,k,marker!="off")
        if cachekey not in cache:
            cache[cachekey]=circuit(*cachekey)
        d=material(cache[cachekey],int(port=='-'),marker)
        checked[(case,k,port,marker)]=d
        p=d.trace().real
        s=-2*d[2,0].imag
        def val(key):
            return float(Fraction(f[key])) if f[key] else None
        p_pred,s_pred,q_pred=map(val,('wave_P','wave_sB','wave_QB'))
        mp,ms,mq=map(val,('mixture_P','mixture_sB','mixture_QB'))
        defined=p>1e-24
        q=s/p if defined else None
        row=dict(case=case,upper=upper,lower=lower,k=k,port=port,marker=marker,
                 P=p,s_B=s,Q_B=q,p_A=d[1,1].real/p if defined else None,
                 p_B=d[2,2].real/p if defined else None,Q_A=-2*d[1,0].imag/p if defined else None,
                 X_A=2*d[1,0].real/p if defined else None,X_B=2*d[2,0].real/p if defined else None,
                 wave_P=p_pred,wave_sB=s_pred,wave_QB=q_pred,mix_P=mp,mix_sB=ms,mix_QB=mq)
        rows.append(row)
        for i,a in enumerate("SAB"):
            for j,b in enumerate("SAB"):
                densities.append(dict(case=case,k=k,port=port,marker=marker,row=a,col=b,
                                      real=d[i,j].real,imag=d[i,j].imag))
        scope=f"{case}/{k}/{port}/{marker}"
        test(scope,"coherent_probability",abs(p-p_pred),"<",1e-11)
        test(scope,"coherent_raw_B",abs(s-s_pred),"<",1e-11)
        if q_pred is None:
            test(scope,"exact_dark_port_mass",p,"<",1e-24)
        else:
            test(scope,"coherent_conditional_B",abs(q-q_pred) if defined else float("inf"),"<",1e-10)
        test(scope,"minimum_raw_eigenvalue",np.linalg.eigvalsh(d).min(),">",-1e-11)
        if marker=="unread":
            test(scope,"mixture_probability",abs(p-mp),"<",1e-11)
            test(scope,"mixture_raw_B",abs(s-ms),"<",1e-11)
            test(scope,"mixture_conditional_B",abs(q-mq),"<",1e-10)
    for case in dict.fromkeys(r["case"] for r in rows):
        for k in range(5):
            for marker,total in (("off",1.),("unread",1.),("read_upper",.5),("read_lower",.5)):
                total_p=sum(checked[(case,k,p,marker)].trace().real for p in "+-")
                test(f"{case}/{k}/{marker}","port_conservation",abs(total_p-total),"<",1e-11)
            for port in "+-":
                get=lambda m:checked[(case,k,port,m)]
                err=np.max(abs(get("unread")-get("read_upper")-get("read_lower")))
                test(f"{case}/{k}/{port}","marker_sum_matrix",err,"<",1e-11)
    unequal=[r for r in rows if r["case"]=="unequal" and r["marker"]=="off"]
    w={r['k']:r for r in unequal if r["port"]=="+"}
    for k in (0,2):
        test(f"unequal/{k}/+/off","witness_probability",w[k]["P"],">",.05)
    test("unequal","signed_B_phase_split",abs(w[0]["Q_B"]-w[2]["Q_B"]),">",.05)
    test("unequal","port_phase_split",abs(w[0]["P"]-w[2]["P"]),">",.10)
    test("unequal","mixture_probability_miss",max(abs(r["P"]-r["mix_P"]) for r in unequal),">",.05)
    test("unequal","mixture_signed_B_miss",max(abs(r["Q_B"]-r["mix_QB"]) for r in unequal if r["P"]>.05),">",.05)
    test("identical/0/-/unread","restored_port",
         abs(checked["identical",0,"-","unread"].trace().real-.5),"<",1e-11)
    save(out/"readings.csv",rows)
    save(out/"density.csv",densities)
    save(out/"checks.csv",tests)
    plot(out,rows)
    print(f"{sum(r['passed'] for r in tests)}/{len(tests)} checks passed")
    for r in tests:
        if not r['passed']:
            print("Frozen miss",r)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--lock",type=Path,default=HERE)
    ap.add_argument("--out",type=Path,default=HERE)
    args=ap.parse_args()
    score(args.lock,args.out)
