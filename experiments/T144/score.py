"""Compare every registered candidate with each actual fixture and keep failures."""
from collections import defaultdict
from math import sqrt
from shared import *


def index(path):
    indexed={}
    for row in read_csv(path):
        indexed[row["world"],row["route"],row["detector"],int(row["receipt"])]=[float(row[f]) for f in FIELDS]
    for w in WORLDS:
        for r in ROUTES:
            for d in DETECTORS:
                indexed[w,r,d,0]=list(map(sum,zip(*(indexed[w,r,d,k] for k in range(1,HORIZON+1)))))
    return indexed


def phases(x):
    if x[0]==0: return [0j]*4
    return [complex(x[j],x[j+1])/x[0] for j in (4,6,8,10)]


def main():
    obs=index("raw-outputs.csv"); pred=index("forecast.csv")
    bins=[]; summary=[]; joint=[]; led=[]; ranges=[]; effects=[]
    labels=("A","B","exchange","H")
    for w in WORLDS:
        for route in ROUTES:
            for det in DETECTORS:
                for k in range(HORIZON+1):
                    x=obs[w,route,det,k]
                    if x[0]>=GATE:
                        a,b,e,h=phases(x)
                        joint.append(dict(world=w,route=route,detector=det,receipt=k,home=x[0],
                                          disk=abs(b-a*a)-(1-abs(a)**2),exchange_gap=abs(e-a),
                                          path_rms=sqrt(max(0.,2-2*h.real))))
                for model in WORLDS:
                    maxbin=pool=0.; bad=0; eligible=0
                    for k in range(HORIZON+1):
                        x=obs[w,route,det,k]; y=pred[model,route,det,k]
                        if x[0]<GATE: continue
                        for lab,av,bv in zip(labels,phases(x),phases(y)):
                            error=abs(av-bv) if y[0]>0 else 2.
                            bins.append(dict(world=w,model=model,route=route,detector=det,receipt=k,phase=lab,
                                    home=x[0],pred_re=bv.real,pred_im=bv.imag,actual_re=av.real,actual_im=av.imag,error=error))
                            if k:
                                maxbin=max(maxbin,error);bad+=error>=.01;eligible+=1
                            else: pool=max(pool,error)
                    x=obs[w,route,det,0]; y=pred[model,route,det,0]
                    values=dict(world=w,model=model,route=route,detector=det)
                    summary.append(dict(**values,eligible=eligible,failed=bad,max_bin=maxbin,max_pooled=pool,
                             outcome_error=max(abs(a-b) for a,b in zip(x[:4],y[:4])),
                             **dict(zip(FIELDS[:4],x[:4]))))
                    for field in FIELDS[12:]:
                        j=FLD[field]
                        led.append(dict(**values,field=field,actual=x[j],prediction=y[j],error=abs(x[j]-y[j])))
                    assert abs(x[FLD["store_loss"]]-x[FLD["bond_gain"]]-x[FLD["bond_heat"]])<1e-10
                    assert abs(x[FLD["cycle"]]-x[FLD["pointer"]]-x[FLD["drive"]])<1e-10
                    ranges.append(dict(**values,open=x[FLD["open"]],rod=x[FLD["rod"]],rod_error=abs(x[FLD["rod"]]-y[FLD["rod"]]),
                                       resistance=x[FLD["resistance"]],resistance_error=abs(x[FLD["resistance"]]-y[FLD["resistance"]])))
            x=obs[w,route,"encounter",0]; y=obs[w,route,"courier",0]
            effects.append(dict(world=w,route=route,capture_delta=x[0]-y[0],
                       max_firing_delta=max(abs(obs[w,route,"encounter",k][FLD["fired"]]-obs[w,route,"courier",k][FLD["fired"]]) for k in range(1,HORIZON+1)),
                       **{lab+"_gap":abs(a-b) for lab,a,b in zip(labels,phases(x),phases(y))}))
    table("scores.csv",summary);table("bin-scores.csv",bins);table("joint.csv",joint)
    table("ledger.csv",led);table("distance.csv",ranges);table("selection.csv",effects)
    # The figure displays original-launch and physically normalized observables.
    rows=[r for r in summary if r["world"]=="live" and r["model"]=="live"]
    desc={"T142":"Largest eligible |phase error|","T143":"Encounter / courier B-phase difference",
          "T144":"RMS departure of B from A²","G206":"Finite detector cycle work (quanta/launch)",
          "G207":"Rod placements / resistance (unit bonds / ohms)"}[EID]
    if EID=="T142": bars=[(r["route"]+" "+r["detector"],r["max_bin"]) for r in rows]
    elif EID=="T143":bars=[(r["world"]+" "+r["route"],r["B_gap"]) for r in effects]
    elif EID=="T144":bars=[(r["world"]+" "+r["route"],r["path_rms"]) for r in joint if r["receipt"]==0 and r["detector"]=="encounter"]
    elif EID=="G206":bars=[(r["route"]+" "+r["detector"],r["actual"]) for r in led if r["model"]==r["world"]=="live" and r["field"]=="cycle"]
    else:bars=[(r["route"]+" "+m,r[m]) for r in ranges if r["world"]==r["model"]=="live" and r["detector"]=="encounter" for m in ("rod","resistance")]
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="690" height="250" viewBox="0 0 690 250">','<rect width="690" height="250" fill="white"/>','<g font-family="sans-serif" fill="#163047">',f'<text x="20" y="32" font-size="19">{EID} · {desc}</text>']
    for i,(label,val) in enumerate(bars):
        y=63+44*i;width=290*val/max(x for _,x in bars)
        svg.append(f'<text x="20" y="{y+13}">{label}</text><rect x="205" y="{y}" width="{width:.5f}" height="17" fill="#16818b"/><text x="{218+width:.3f}" y="{y+14}">{val:.6f}</text>')
    Path("figure.svg").write_text("\n".join(svg+["</g></svg>"])+"\n")


if __name__=="__main__":main()
