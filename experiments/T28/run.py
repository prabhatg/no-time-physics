"""Score locked history forecasts and compare local executions against synchronous propagation."""
import argparse
import cmath
import csv
import hashlib
import math
import os
from pathlib import Path
os.environ["OMP_NUM_THREADS"]="1"
os.environ["OPENBLAS_NUM_THREADS"]="1"
from events import build,execute
from matrix import evolve
from network import CASES,write_table

HERE=Path(__file__).resolve().parent


def measure(r,l):
    ar=abs(r)**2
    al=abs(l)**2
    p=ar+al
    c=l*r.conjugate()
    obs=dict(R_re=float(r.real),R_im=float(r.imag),L_re=float(l.real),L_im=float(l.imag),
             P_R=float(ar),P_L=float(al),P=float(p),cross_re=float(c.real),cross_im=float(c.imag),
             raw_Q=float(-2*c.imag),X=None,Q=None,Z=None,relative_phase=None)
    if p>=1e-24:
        obs.update(X=float(2*c.real/p),Q=float(-2*c.imag/p),Z=float((ar-al)/p))
    if abs(c)>=1e-14:
        obs["relative_phase"]=cmath.phase(c)
    return obs


def figure(out,detectors):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"]="T28"
    import matplotlib.pyplot as plt
    fig,(ax,cl)=plt.subplots(1,2,figsize=(9.6,3.9),layout="constrained")
    pat=[r for r in detectors if r["case"]=="patterned"]
    xs=[r["x"] for r in pat]
    ax.plot(xs,[r["P"] for r in pat],"o-",color="#335a86",label="Coherent")
    ax.plot(xs,[r["classical_P"] for r in pat],"s--",color="#b46225",label="Classical")
    ax.set(xlabel="Detector position (rail shifts)",ylabel="Probability per launch",
           xticks=xs[::2])
    ax.legend(frameon=False)
    for lab,color in (("rest_A","#335a86"),("rest_B","#b46225")):
        r=next(r for r in detectors if r["case"]==lab)
        cl.plot([0,r["Z"]],[0,r["Q"]],"o-",color=color,label=lab.replace("rest_","Probe "))
    import numpy as np
    theta=np.linspace(0,2*np.pi,256)
    cl.plot(np.cos(theta),np.sin(theta),color="#aaa",lw=1,zorder=0)
    cl.set(xlabel="Rest polarization Z",ylabel="Signed rest quadrature Q",
           xlim=(-1.12,1.12),ylim=(-1.12,1.12),aspect="equal")
    cl.legend(frameon=False,loc="lower center")
    fig.savefig(out/"T28_local_clock.svg",metadata={"Date":None})
    plt.close(fig)


def score(out,lock):
    out.mkdir(parents=True,exist_ok=True)
    for line in (lock/"lock.sha256").read_text().splitlines():
        digest,n=line.split()
        if hashlib.sha256((lock/n).read_bytes()).hexdigest()!=digest:
            raise ValueError("Frozen input changed: "+n)
    with (lock/"forecast.csv").open() as f:
        ref={(r["case"],int(r["x"])):r for r in csv.DictReader(f)}
    with (lock/"calibration.csv").open() as f:
        rates={r["material"]:float(r["theta_fit"]) for r in csv.DictReader(f)}
    with (lock/"bench.csv").open() as f:
        bench=list(csv.DictReader(f))
    detectors,history,layer_rows,policies,tests=[],[],[],[],[]
    def test(case,name,value,op,limit):
        ok=value<limit if op=="<" else value>limit
        tests.append(dict(scope=case,test=name,value=float(value),relation=op,limit=limit,passed=int(ok)))
    nominal={"blank":0.,"A":.1,"B":.2,"H":math.pi/4,"M":math.pi/2}
    for r in bench:
        a=nominal[r["material"]]
        true=complex(math.cos(a),0) if r["input"]==r["output"] else complex(0,-math.sin(a))
        got=complex(float(r['measured_re']),float(r['measured_im']))
        test(r["material"]+r["input"]+r["output"],"signed_bypass_calibration",abs(got-true),"<",1e-11)
    order_difference=False
    for case,(depth,ring) in CASES.items():
        synchronous,norms=evolve(case)
        for i,norm in enumerate(norms,1):
            layer_rows.append(dict(case=case,completed_layer=i,norm=norm))
        test(case,"synchronous_layer_norm",max(abs(p-1) for p in norms),"<",1e-11)
        orders=[]
        for sched in ("fifo","lifo","random","relabel_random"):
            graph,seeds,coords=build(case,relabel=sched=="relabel_random")
            result,seq=execute(graph,seeds,sched)
            inv={j:loc for loc,j in coords.items()}
            evaluated=[inv[j] for j in seq]
            orders.append(evaluated)
            highest=0
            back=0
            for ix,(j,(d,x)) in enumerate(zip(seq,evaluated)):
                highest=max(highest,d)
                back=max(back,highest-d)
                history.append(dict(case=case,policy=sched,step=ix,vertex_id=j,depth_audit=d,
                                    position_audit=x,kind="detector" if d==depth else "collision"))
            ports={inv[j][1]:vals for j,vals in result.items()}
            norms=[]
            amplitude_errors,raw_errors,cond_errors,sync_errors,phase_errors=[],[],[],[],[]
            for x,(r,l) in sorted(ports.items()):
                expect=ref[case,x]
                read=measure(r,l)
                norms.append(read["P"])
                for field in ("R_re","R_im","L_re","L_im"):
                    amplitude_errors.append(abs(float(expect[field])-read[field]))
                for field in ("P_R","P_L","P","cross_re","cross_im","raw_Q"):
                    raw_errors.append(abs(float(expect[field])-read[field]))
                for field in ("X","Q","Z"):
                    if (expect[field]=="") != (read[field] is None):
                        raise RuntimeError("Inconsistent definition of the dark port")
                    if read[field] is not None:
                        cond_errors.append(abs(float(expect[field])-read[field]))
                if (expect["relative_phase"]=="") != (read["relative_phase"] is None):
                    raise RuntimeError("Inconsistent phase support")
                if read["relative_phase"] is not None:
                    delta=float(expect["relative_phase"])-read["relative_phase"]
                    phase_errors.append(abs(math.atan2(math.sin(delta),math.cos(delta))))
                sr,sl=synchronous[x]
                sync_errors.append(max(abs(sr-r),abs(sl-l)))
                if sched=="fifo":
                    detectors.append(dict(case=case,x=x,**read,sync_R_re=float(sr.real),
                        sync_R_im=float(sr.imag),sync_L_re=float(sl.real),sync_L_im=float(sl.imag),
                        classical_P=float(expect["classical_P"]),
                        count_P=float(expect["count_P"]) if expect["count_P"] else None))
            scope=f"{case}/{sched}"
            for name,arr,tol in (("history_amplitudes",amplitude_errors,1e-11),
                                 ("history_raw_channels",raw_errors,1e-11),
                                 ("history_conditional_QXZ",cond_errors,1e-9),
                                 ("history_relative_phase",phase_errors,1e-9),
                                 ("independent_synchronous_amplitudes",sync_errors,1e-11)):
                test(scope,name,max(arr,default=0),"<",tol)
            test(scope,"norm",abs(sum(norms)-1),"<",1e-11)
            test(scope,"all_vertices_once",int(len(seq)==len(set(seq))==len(graph)),">",.5)
            policies.append(dict(case=case,policy=sched,collision_firings=len(seq)-len(ports),
                                 detector_firings=len(ports),boundary_messages=len(seeds),
                                 max_depth_inversion=back,probability=sum(norms),
                                 max_vs_synchronous=max(sync_errors),max_vs_history=max(amplitude_errors)))
        order_difference|=any(order!=orders[0] for order in orders[1:])
    test("all","distinct_firing_orders",int(order_difference),">",.5)
    dr={(r['case'],r['x']):r for r in detectors}
    for case in ("one_A","one_B"):
        test(case,"classical_one_vertex_fits",
             max(abs(r["classical_P"]-r["P"]) for r in detectors if r["case"]==case),"<",1e-11)
    for case in ("rest_A","rest_B"):
        a=rates[case[-1]]
        for x in range(5):
            r=dr[case,x]
            expected=(.2,math.sin(14*a),math.cos(14*a))
            test(f"{case}/{x}","calibrated_rest_clock",max(abs(r[f]-v) for f,v in
                 zip(("P","Q","Z"),expected)),"<",1e-11)
    test("light","right_edge_mass",dr["light",9]["P"],">",1-1e-12)
    for case in ("mass_A","mass_B"):
        test(case,"off_edge_mass",1-dr[case,9]["P"],">",.04)
    test("placement","rightmost_split",abs(dr["placement_AB",2]["P"]-dr["placement_BA",2]["P"]),">",.02)
    test("patterned","bright_signed_response",max(abs(r["Q"]) for r in detectors if
         r["case"]=="patterned" and r["P"]>.02),">",.05)
    test("mass_or_pattern","classical_probability_miss",
         max(abs(r["P"]-r["classical_P"]) for r in detectors if r["case"] in
             ("mass_A","mass_B","patterned")),">",.01)
    test("dark_interferometer","dark_exit",dr["dark_interferometer",-1]["P"],"<",1e-24)
    test("dark_interferometer","bright_exit",dr["dark_interferometer",1]["P"],">",1-1e-12)
    test("dark_interferometer","classical_dark_exit",abs(dr["dark_interferometer",-1]["classical_P"]-.5),"<",1e-11)
    for n,data in (("detectors",detectors),("events",history),("layer_norms",layer_rows),
                   ("schedules",policies),("checks",tests)):
        write_table(out/(n+".csv"),data)
    figure(out,detectors)
    print(f"{sum(r['passed'] for r in tests)}/{len(tests)} checks passed")
    for r in tests:
        if not r['passed']:
            print('Frozen miss:',r)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--lock",type=Path,default=HERE)
    ap.add_argument("--out",type=Path,default=HERE)
    args=ap.parse_args()
    score(args.out,args.lock)
