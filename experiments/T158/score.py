"""Pooled and per-receipt scoring, reset thermodynamics, trace and marker summaries."""
import cmath,math
from collections import defaultdict
from shared import *

def index(p):
    d={}
    for row in csvrows(p):d[row["world"],row["route"],int(row["receipt"])]={k:float(row[k]) for k in FIELDS}
    for w in WORLDS:
        for r in ROUTES:d[w,r,0]={k:sum(d[w,r,i][k] for i in range(1,HORIZON+1)) for k in FIELDS}
    return d
def readouts(x):
    def z(u,v):return complex(x[u],x[v])/x["home"]
    return dict(A=z("ax","ay"),B=z("bx","by"),Bz=x["bz"]/x["home"],
                exchange=z("ex","ey"),H=z("hx","hy"))
def thermal_observation(log,ob):
    rw={(int(q["initial"]),int(q["final"])):q for q in log}
    mass=lambda i,j:float(rw[i,j]["mass"])
    p=mass(1,0)+mass(1,1); end=mass(0,1)+mass(1,1)
    def average(k):return sum(float(q["mass"])*float(q[k]) for q in log)
    S=lambda x:-(x*math.log(x)+(1-x)*math.log1p(-x)) if 0<x<1 else 0.
    work=average("work");heat=average("heat");delta=average("delta")
    assert abs(work-heat-delta)<1e-10
    up=float(rw[0,1]["forward"]);down=float(rw[0,1]["reverse"])
    assert abs(math.log(up/down)+3)<1e-9
    return dict(input_one=p,residual_one=end,stroke_work=work,heat_to_bath=heat,delta_energy=delta,
                entropy_production=S(end)-S(p)+heat,minimum_additional_restore_work=S(end)-end,
                stroke_up=up,stroke_down=down,forward_reverse_conditional_ratio=up/down,
                heat_absorbed_during_reading=p,latch_read_capture_drive=.2*ob["armed"]+.125*(ob["read"]+ob["home"])+.25*ob["bypass"])
def main():
    x=index("raw.csv");y=index("forecast.csv")
    thermal=csvrows("thermal-events.csv"); reset_guess=csvrows("reset-forecast.csv")
    rows=[]; bins=[]; rr=[]; traces=[]; joint=[]; mm=[]
    logs=csvrows("causal-traces.csv")
    for w in WORLDS:
        for r in ROUTES:
            trace=[a for a in logs if a["world"]==w and a["route"]==r]
            traces.append(dict(world=w,route=r,histories=len(trace),all_observed_receiver_traces_equal=sum(int(a["observed_receiver_trace_equal"]) for a in trace),
                      reordered_histories=sum(a["primary_first_events"]!=a["secondary_first_events"] for a in trace),
                      reordered_mass=sum(float(a["weight"]) for a in trace if a["primary_first_events"]!=a["secondary_first_events"])))
            for k in range(HORIZON+1):
                ob=x[w,r,k]
                if ob["home"]>=1e-6:
                    a=readouts(ob);joint.append(dict(world=w,route=r,receipt=k,rms_bloch=sqrt0(2-2*a["H"].real),
                                                    z_mean=a["Bz"],home=ob["home"]))
            for m in WORLDS:
                val=dict(world=w,model=m,route=r);max_bin=pool=0.;bad=cnt=0
                for k in range(HORIZON+1):
                    ob=x[w,r,k];pred=y[m,r,k]
                    if ob["home"]<1e-6:continue
                    oj=readouts(ob);pj=readouts(pred) if pred["home"]>0 else {}
                    for lab,actual in oj.items():
                        err=abs(actual-pj[lab]) if lab in pj else 2.
                        bins.append(dict(**val,receipt=k,meter=lab,mass=ob["home"],actual_re=actual.real,actual_im=actual.imag,
                              pred_re=pj.get(lab,0).real,pred_im=pj.get(lab,0).imag,error=err))
                        if k:cnt+=1;bad+=err>=TOL;max_bin=max(max_bin,err)
                        else:pool=max(pool,err)
                ob=x[w,r,0];pred=y[m,r,0]
                outcome=max(abs(ob[k]-pred[k]) for k in ("home","bypass","blank","timeout"))
                rows.append(dict(**val,eligible=cnt,failures=bad,max_bin=max_bin,max_pooled=pool,outcome=outcome,home=ob["home"],bypass=ob["bypass"],blank=ob["blank"],timeout=ob["timeout"]))
                for field in FIELDS[13:]:
                    mm.append(dict(**val,meter=field,actual=ob[field],pred=pred[field],error=abs(ob[field]-pred[field])))
                tx=thermal_observation([z for z in thermal if z["world"]==w and z["route"]==r],ob);ty=next(z for z in reset_guess if z["world"]==m and z["route"]==r)
                for key,a in tx.items():rr.append(dict(**val,meter=key,actual=a,pred=float(ty[key]),error=abs(a-float(ty[key]))))
    table("scores.csv",rows);table("bin-scores.csv",bins);table("joint.csv",joint)
    table("meters.csv",mm);table("reset.csv",rr);table("order.csv",traces)
    metric={"T157":("Eligible reunion error","m"),"T158":("Actual home capture probability","h"),
            "T159":("Pooled Bloch-vector RMS mismatch","j"),"G221":("Outbound marker contacts","r"),
            "G222":("Reset heat per original launch","t")}[ID]
    title,key=metric
    if key in ("m","h"):bars=[(a["world"]+" "+a["route"],a["max_bin" if key=="m" else "home"]) for a in rows if a["world"]==a["model"]]
    elif key=="j":bars=[(a["world"]+" "+a["route"],a["rms_bloch"]) for a in joint if a["receipt"]==0]
    else:bars=[(a["world"]+" "+a["route"],a["actual"]) for a in (mm if key=="r" else rr) if a["world"]==a["model"] and a["meter"]==("out_hits" if key=="r" else "heat_to_bath")]
    height=70+len(bars)*37
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="670" height="{height}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#153547">',f'<text x="18" y="30" font-size="20">{ID} · {title}</text>']
    for j,(name,v) in enumerate(bars):
        p=52+j*37; width=v/max(1e-14,max(b for _,b in bars))*285
        svg.append(f'<text x="18" y="{p+13}">{name}</text><rect x="200" y="{p}" height="15" width="{width:.4f}" fill="#127577"/><text x="{210+width:.3f}" y="{p+13}">{v:.5g}</text>')
    Path("figure.svg").write_text("\n".join(svg+["</g></svg>"])+"\n")
def sqrt0(x):return math.sqrt(max(0,x))
if __name__=="__main__":main()
