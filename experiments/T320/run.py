"""Frozen forecasts and independent scoring of funded guide returns."""
import csv, json, math, sys
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape
import numpy as np
from clock import spin,derivative,ensemble_one
from material import forecasts,benchmark
from ruler import probe

CFG=json.loads(Path("study.json").read_text())
ID=CFG["id"]
WIT=("0000000010100","0001010000000")
SLOPES=(.3281946240,1.1302125585)
GRID=(-.45,-.16,-.08,-.04,0.,.04,.08,.16,.45)
N=2**27
REF=2**26
GAINS=(.91,.87,.93)
DARK=(.013,-.009,.006)
ETA=.94
CASES=((5,14,2,.51,10),(6,16,1,.63,11),(7,16,2,.74,9))
AXES="xyz"

def write(name,rows):
    with open(name,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader()
        for r in rows:
            w.writerow({k:format(float(v),".14g") if isinstance(v,(float,np.floating)) else v for k,v in r.items()})

def load(name):
    with open(name) as f:return list(csv.DictReader(f))

def traces(mode):
    for case,(width,bank,pat,angle,budget) in enumerate(CASES):
        branches=forecasts if mode=="forecast" else benchmark
        for hist,p,home,_ in branches((width,bank,pat,angle)):
            seq=tuple((e[3],e[5]) for e in hist)
            word="".join(str(s) for _,s in seq);count=sum(n for n,_ in seq)
            mark=max(max(e[0],e[1]) for e in hist)
            route="/".join(str(x) for x in [1]+[e[1] for e in hist])
            status="motion_miss" if not home else "recorder_exhausted" if count+1>budget else "funded"
            record=f"{len(hist)}.{sum(s for _,s in seq)}.{hist[-1][4]}.{count}"
            out=dict(case=case,word=word,p=float(p),status=status,
                     record=record if status=="funded" else "",requested_writes=count,
                     actual_writes=min(count,budget),terminal_paid=int(status=="funded"),
                     route=route,occupancies="".join(str(n) for n,_ in seq),mark=mark,
                     material_mask=hist[-1][7],audit_tokens=len(hist)+1)
            yield out,seq

def value(r,seq,mode):
    case=r["case"];w=CASES[case][0];mark=r["mark"];mask=r["material_mask"]
    if ID in ("G383","G384"):
        i=int(mode=="score");l,e=probe(w,mark,mask,i);le,ee=probe(w,mark,0,i)
        if ID=="G383":return dict(length=l,rigid=le)
        return dict(length=l,echo=e,empty_inferred=e*le/ee)
    if ID=="T322":
        if mode=="forecast":
            vec=spin(seq,.45,"forecast")
            return {k:v for k,v in zip(AXES,vec)}
        vec=ensemble_one(seq,.45,0);adverse=ensemble_one(seq,.45,.12)
        return {**dict(zip(AXES,vec)),**{"quad_"+k:v for k,v in zip(AXES,adverse)}}
    g=(.45,-.45,0.) if ID=="T321" else GRID
    return {key(k,t):v for t in g for k,v in zip(AXES,spin(seq,t,mode))}
def key(a,t):return f"{a}{t:+.2f}"

def calibration():
    rng=np.random.default_rng(77180)
    rows=[];fits=[]
    for a,g,d in zip(AXES,GAINS,DARK):
        counts=[int(rng.binomial(REF,(1+d+h*g)/2)) for h in (-1,+1)]
        lo,hi=[2*x/REF-1 for x in counts]
        dg=(hi-lo)/2;dd=(hi+lo)/2
        var=sum(1-v*v for v in (lo,hi))/(4*REF)
        fits.append((dg,dd,var))
        for h,count in zip((-1,1),counts):
            rows.append(dict(axis=a,standard=h,prepared=REF,plus=count,fit_gain=dg,fit_offset=dd,gain_variance=var))
    return rows,fits

def forecast():
    rows=[]
    for r,seq in traces("forecast"):
        if r["status"]=="funded":
            obs=value(r,seq,"forecast")
            rows.append({**{k:r[k] for k in ("case","word","p","record","mark")},**obs})
    write("forecast.csv",rows)

def draws(paths, fits):
    # Multinomial on path probabilities, independent Bernoulli detection and readout.
    rng=np.random.default_rng(320118 if ID=="T320" else 321118)
    rows=[]; rates={}
    angles=GRID if ID=="T320" else (-.45,0.,.45)
    axes="x" if ID=="T320" else AXES
    for case in range(len(CASES)):
        active=[r for r in paths if r["case"]==case]
        p=np.array([r["p"] for r in active]);p/=sum(p)
        for t in angles:
            for a in axes:
                i=AXES.index(a);g,b,var=fits[i]
                ns=rng.multinomial(N,p)
                for r,n in zip(active,ns):
                    det=int(rng.binomial(n,ETA)) if r["status"]=="funded" else 0
                    up=int(rng.binomial(det,(1+DARK[i]+GAINS[i]*r[key(a,t)])/2)) if det else 0
                    obs=((2*up/det-1)-b)/g if det else ""
                    rows.append(dict(case=case,tilt=t,axis=a,word=r["word"],status=r["status"],
                        launches=int(n),detected=det,plus=up,minus=det-up,estimated=obs))
                    if case==0 and r["word"] in WIT:
                        raw=2*up/det-1
                        rates[r["word"],a,t]=(obs,(1-raw*raw)/(det*g*g))
    write("shots.csv",rows)
    return rates

def slopes(rates,fit):
    out=[]
    for w,truth in zip(WIT,SLOPES):
        pairs={}
        for h in (.16,.08,.04):
            (p,vp),(m,vm)=rates[w,"x",h],rates[w,"x",-h]
            val=(p-m)/(2*h);raw_var=(vp+vm)/(4*h*h)
            pairs[h]=(val,raw_var)
            out.append(dict(word=w,scheme="central",h=h,estimate=val,se=math.sqrt(raw_var+val*val*fit[2]/fit[0]**2),target=truth))
        (d,u),(e,v)=pairs[.04],pairs[.08]
        val=(4*d-e)/3
        se=math.sqrt((16*u+v)/9+val*val*fit[2]/fit[0]**2)
        out.append(dict(word=w,scheme="richardson",h=.04,estimate=val,se=se,target=truth))
    write("slopes.csv",out);return out

def fig(rows):
    title=escape(CFG["title"])
    ss=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 324"><rect width="700" height="324" fill="white"/>',
        f'<g font-family="sans-serif" fill="#172935"><text x="18" y="26">{title}</text>',
        '<text x="18" y="54">Exact issued-launch probabilities by preparation</text>',
        '<path d="M64 72V246H640" fill="none" stroke="#465863"/><text x="22" y="79">1.0</text><text x="33" y="245">0</text>']
    for j,r in enumerate(rows):
        for k,col in enumerate(("funded","guaranteed_issued","success_issued")):
            h=171*r[col];x=89+175*j+32*k
            ss.append(f'<rect x="{x}" y="{246-h:.4f}" width="28" height="{h:.4f}" fill="{("#8ca8b0","#176c74","#cb8a51")[k]}"/>')
        ss.append(f'<text x="{90+175*j}" y="267">Case {j}</text>')
    ss.append('<text x="24" y="302">Grey: funded · teal: count-record guarantee · ochre: delivered guarantee</text></g></svg>')
    Path("figure.svg").write_text("\n".join(ss)+"\n")

def score():
    forecast_rows={(int(r["case"]),r["word"]):r for r in load("forecast.csv")}
    obsrows=[];rows=[]; bins=defaultdict(list)
    keys={"G383":["length"],"G384":["empty_inferred"],"T322":list(AXES),
          "T320":[key("x",.45)],"T321":[key(a,t) for a in AXES for t in (-.45,.45)]}[ID]
    # Paid count is the only information in minimax bins; mark/mask/word stay hidden.
    for (case,w),r in forecast_rows.items():
        bins[case,r["record"]].append([float(r[k]) for k in keys])
    bands={k:np.ptp(v,axis=0).max()/2 for k,v in bins.items()}
    for r,seq in traces("score"):
        obs={};err=0.;extra=0.;other=0.;passind=0;radius=0.
        if r["status"]=="funded":
            f=forecast_rows[r["case"],r["word"]];obs=value(r,seq,"score")
            err=max(abs(obs[k]-float(f[k])) for k in obs if k in f)
            assert abs(float(f["p"])-r["p"])<1e-11 and f["record"]==r["record"]
            radius=bands[r["case"],r["record"]];passind=int(radius<=.01+1e-12)
            if ID=="G383": extra=abs(obs["rigid"]-obs["length"])
            if ID=="G384": extra=obs["empty_inferred"]-obs["length"]
            if ID=="T322":extra=max(abs(obs[k]-obs["quad_"+k]) for k in AXES)
            if ID=="T320":extra=max(abs(obs[key("x",t)]) for t in GRID)
            if ID=="T321":
                extra=max(abs(obs[key("x",.45)]+obs[key("x",-.45)]),
                     *(abs(obs[key(a,.45)]-obs[key(a,-.45)]) for a in "yz"))
                other=abs(obs[key("z",.45)]-math.cos(.31*len(seq)+.26*sum(s for _,s in seq)))
        rows.append({**r,**obs,"solver_error":err,"record_radius":radius if obs else "",
                     "guarantee":passind,"comparison":extra if obs else "","secondary":other if obs else ""})
    # Nonreadings occupy full probability mass but have blank observables.
    cols=dict.fromkeys(k for r in rows for k in r)
    write("paths.csv",[{k:r.get(k,"") for k in cols} for r in rows])
    stats=[]
    for case in range(len(CASES)):
        ps=[r for r in rows if r["case"]==case]
        fs=[r for r in ps if r["status"]=="funded"]
        losses=lambda s:sum(r["p"] for r in ps if r["status"]==s)
        fund=losses("funded");guar=sum(r["p"]*r["guarantee"] for r in fs)
        eff=ETA if ID in ("T320","T321") else 1.
        act=sum(r["p"]*r[keys[0]] for r in fs)
        stats.append(dict(case=case,motion_miss=losses("motion_miss"),exhausted=losses("recorder_exhausted"),
             funded=fund,detector_loss=fund*(1-eff),detected_issued=fund*eff,guaranteed_issued=guar,
             guaranteed_given_funded=guar/fund,success_issued=guar*eff,
             mean_given_funded=act/fund,signal_issued=act*eff,
             max_count_radius=max(r["record_radius"] for r in fs),max_solver=max(r["solver_error"] for r in fs),
             min_comparison=min(r["comparison"] for r in fs),max_comparison=max(r["comparison"] for r in fs),
             max_secondary=max(r["secondary"] for r in fs)))
        assert abs(sum(r["p"] for r in ps)-1)<1e-10
    if ID in ("T320","T321"):
        refs,fits=calibration();write("calibration.csv",refs)
        rates=draws(rows,fits)
        if ID=="T320":slopes(rates,fits[0])
        tests=[]
        for w in WIT:
            f=forecast_rows[0,w]
            if ID=="T320":
                for t in GRID:
                    estimate,variance=rates[w,"x",t]
                    target=float(f[key("x",t)])
                    # Calibration offset/gain covariance is bounded by worst-signed addition.
                    sigma=math.sqrt(variance+(1+abs(estimate))**2*fits[0][2]/fits[0][0]**2)
                    tests.append(dict(word=w,axis="x",angle=t,estimate=estimate,target=target,
                                      sigma=sigma,criterion="individual mean error <=0.01",passes=int(abs(estimate-target)<=.01)))
            else:
                for a in AXES:
                    i=AXES.index(a);g,b,vg=fits[i]
                    pos,vp=rates[w,a,.45];neg,vn=rates[w,a,-.45]
                    residue=pos+neg if a=="x" else pos-neg
                    variance=vp+vn+((abs(residue)+(2 if a=="x" else 0))/g)**2*vg
                    sigma=math.sqrt(variance)
                    tests.append(dict(word=w,axis=a,angle=.45,estimate=residue,target=0.,
                                      sigma=sigma,criterion="absolute parity residual <=3.5 SE",passes=int(abs(residue)<=3.5*sigma)))
        write("analyzer_checks.csv",tests)
    write("scores.csv",stats);fig(stats)

if __name__=="__main__": {"forecast":forecast,"score":score}[sys.argv[1]]()
