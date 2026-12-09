import csv,json,sys
from pathlib import Path
from model import read
from xml.sax.saxutils import escape

cfg=json.loads(Path("cases.json").read_text())

def save(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader();w.writerows(rows)

if sys.argv[1]=='freeze':
    rows=[]
    for c in cfg["cases"]:
        a,b,_,_=read(c,cfg)
        rows.append(dict(case=c["name"],candidate=a,rival=b))
    save("forecasts.csv",rows)
elif sys.argv[1]=='score':
    scores=[]
    with open("forecasts.csv") as fp:
        for c,f in zip(cfg["cases"],csv.DictReader(fp),strict=True):
            assert c["name"]==f["case"]
            cap=c["capacity"]
            required=c.get("laps",1)
            # An exhausted register prevents acquisition of an endpoint.
            status="exhausted" if cap<required else "returned"
            evidence={}
            if status=="returned":
                fine,_,end,evidence=read(c,cfg,192)
                status="missed" if end>c["gate"] else "returned"
            row=dict(f,status=status,measured='',signed_candidate='',signed_rival='',refinement='',evaluator_trace=json.dumps(evidence,sort_keys=True))
            if status=="returned":
                coarse=read(c,cfg,96)[0]
                row.update(measured=fine,signed_candidate=float(f["candidate"])-fine,signed_rival=float(f["rival"])-fine,refinement=fine-coarse)
            scores.append(row)
    save("scores.csv",scores)
    good=[r for r in scores if r["status"]=="returned"]
    tol=cfg["tolerance"]
    peak=max(good,key=lambda r:abs(r["signed_rival"]))
    summary=dict(issued=len(scores),returned=len(good),missed=sum(r["status"]=="missed" for r in scores),exhausted=sum(r["status"]=="exhausted" for r in scores),candidate_pass=sum(abs(r["signed_candidate"])<=tol for r in good),rival_pass=sum(abs(r["signed_rival"])<=tol for r in good),peak_case=peak["case"],peak_observed=peak["measured"],peak_rival=float(peak["rival"]),peak_rival_signed=peak["signed_rival"],max_candidate_error=max(abs(r["signed_candidate"]) for r in good),max_refinement=max(abs(r["refinement"]) for r in good))
    Path("summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    m=max(max(abs(r["signed_rival"]),abs(r["signed_candidate"])) for r in good)
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="300"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="13">',f'<text x="10" y="20">Signed prediction errors ({escape(cfg["units"])}). Blue candidate, red rival.</text>',f'<text x="170" y="46">−{m:.4g}</text><text x="417" y="46">0</text><text x="650" y="46">+{m:.4g}</text>']
    for i,r in enumerate(good):
        y=76+26*i
        out.append(f'<text x="12" y="{y}">{escape(r["case"])}</text><line x1="170" y1="{y}" x2="670" y2="{y}" stroke="#ddd"/>')
        for key,color,j in [('signed_candidate','#0077aa',-3),('signed_rival','#b23431',3)]:
            out.append(f'<circle cx="{420+245*r[key]/m}" cy="{y+j}" r="3" fill="{color}"/>')
    Path("figure.svg").write_text("".join(out)+"</g></svg>\n")
else:
    raise ValueError(sys.argv[1])
