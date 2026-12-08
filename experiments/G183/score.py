"""Predeclared comparisons and exact-text SVG; positive and counter-worlds retained."""
from collections import defaultdict
from math import pi, cos, sin
from common import PAR, EXP, read_csv, write_csv

clock = EXP.startswith("T")
tol = PAR["clock_threshold"] if clock else PAR["other_threshold"]


def phase(r):
    a = 2*pi*PAR["phase_cycles"]*(r-1)
    return complex(cos(a),sin(a)) if clock else r


def figure(rows):
    # Signed changes offer a view of direction as well as decision margins.
    choose = [r for r in rows if r["world"]=="metric" and r["case"]!="flat"
              and r["rule"] in ("metric","photon_medium")]
    keys = list(dict.fromkeys((r["case"],r["channel"]) for r in choose))
    values = [r[k]-1 for r in choose for k in ("measured_ratio","predicted_ratio")]
    lim = max(abs(v) for v in values) * 1.15 or 0.01
    lo,hi=130,678
    def x(v): return (lo+hi)/2+v*(hi-lo)/2/lim
    hh = 128+len(keys)*42
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{hh}" viewBox="0 0 720 {hh}">',
         '<rect width="100%" height="100%" fill="white"/>',
         '<g font-family="sans-serif" fill="#172b40">',
         f'<text x="16" y="26" font-size="19">{EXP} | Signed response relative to the flat fixture</text>',
         '<text x="16" y="47" font-size="13">● Measured in metric fixture　 × Metric forecast　 □ Photon-medium forecast</text>']
    for pct in (-1,-.5,0,.5,1):
        v=pct*lim
        svg.append(f'<path d="M{x(v):.2f} 70 V{hh-43}" stroke="#d9e1e8"/>')
        svg.append(f'<text x="{x(v):.2f}" y="{hh-26}" text-anchor="middle" font-size="11">{v:+.3f}</text>')
    for i,(case,ch) in enumerate(keys):
        val=[r for r in choose if r["case"]==case and r["channel"]==ch]
        a=next(r for r in val if r["rule"]=="metric")
        b=next(r for r in val if r["rule"]=="photon_medium")
        yy=84+i*42
        label=case.replace("_"," ")+(f" {ch[1:]}" if ch!="main" else "")
        svg.append(f'<text x="10" y="{yy+4}" font-size="12">{label}</text>')
        xm=x(a["measured_ratio"]-1)
        xf=x(a["predicted_ratio"]-1)
        xr=x(b["predicted_ratio"]-1)
        svg.extend([f'<circle cx="{xm:.2f}" cy="{yy-6}" r="4.3" fill="#146fa0"/>',
                    f'<path d="M{xf-4:.2f} {yy+6} l8 8 m-8 0 l8 -8" fill="none" stroke="#07866b" stroke-width="1.8"/>',
                    f'<rect x="{xr-4:.2f}" y="{yy-3}" width="7" height="7" fill="none" stroke="#ad4a0f" stroke-width="1.8"/>'])
    svg.append(f'<text x="402" y="{hh-5}" text-anchor="middle" font-size="12">Measured or predicted ratio minus one (dimensionless)</text></g></svg>')
    open("figure.svg","w").write("\n".join(svg)+"\n")


def run():
    preds=read_csv("predictions.csv")
    obs=read_csv("instrument.csv")
    keyed={(x["case"],x["channel"],x["world"],int(x["cells"])):float(x["ratio"]) for x in obs}
    rows=[]
    for (case,channel,world,grid),r in keyed.items():
        if grid!=max(PAR["source_grids"]):
            continue
        prev=keyed[case,channel,world,grid//2]
        for p in preds:
            if (p["case"],p["channel"])!=(case,channel): continue
            pred=float(p["ratio"])
            if clock:
                err=abs(complex(float(p["real"]),float(p["imag"]))-phase(r))
            else:
                err=abs(pred-r)
            rows.append(dict(case=case,channel=channel,world=world,rule=p["rule"],measured_ratio=r,
                             predicted_ratio=pred,observed_real=(phase(r).real if clock else ""),
                             observed_imag=(phase(r).imag if clock else ""),error=err,limit=tol,
                             passes=int(err<=tol),refinement_error=abs(phase(prev)-phase(r))))
    write_csv("observations.csv",list(rows[0]),rows)
    figure(rows)


if __name__=="__main__":
    run()
