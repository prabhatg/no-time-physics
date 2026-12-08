import csv
import html
import json
import sys
from pathlib import Path
import study

def make_figure():
    with open("observations.csv") as handle:
        rows=list(csv.DictReader(handle))
    names=list(dict.fromkeys(r["observable"] for r in rows))
    models=list(dict.fromkeys(r["model"] for r in rows))
    worst={(n,m):max(float(r["absolute_error"]) for r in rows if r["observable"]==n and r["model"]==m) for n in names for m in models}
    limit=.01 if study.study["id"].startswith("T") else .02
    h=95+65*len(names); top=max(max(worst.values())*1.05,limit*1.8)
    scale=360/top
    def esc(s):return html.escape(str(s))
    objects=[f'<svg xmlns="http://www.w3.org/2000/svg" width="740" height="{h}" viewBox="0 0 740 {h}"><title>{esc(study.study["title"])}</title><rect width="740" height="{h}" fill="white"/><g font-family="sans-serif" font-size="14" fill="#18293b">',f'<text x="20" y="25" font-size="18">{study.study["id"]} · Maximum absolute forecast error</text>','<text x="20" y="49">Blue: calibrated exchange   ·   Orange: rival   ·   Dashed: registered limit</text>']
    for i,n in enumerate(names):
        y=80+i*65
        objects.append(f'<text x="20" y="{y+13}">{esc(n.replace("_"," "))}</text>')
        for index,m in enumerate(models):
            val=worst[n,m]; yy=y+18*index; w=scale*val
            objects.append(f'<rect x="135" y="{yy-10}" width="{w:.4f}" height="12" fill="{["#226a91","#c36632"][index]}"/><text x="{143+w:.4f}" y="{yy}">{val:.5f}</text>')
        x=135+scale*limit
        objects.append(f'<path d="M{x:.4f},{y-13} v37" stroke="#272d30" stroke-dasharray="3 3"/>')
    objects.append(f'<text x="20" y="{h-10}">Errors use each observable’s registered units. See observations.csv for every held reading.</text></g></svg>')
    Path("figure.svg").write_text("\n".join(objects)+"\n")

if sys.argv[1]=="freeze":
    study.freeze()
elif sys.argv[1]=="score":
    summary=study.score()
    Path("summary.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    make_figure()
else:
    raise SystemExit("use freeze or score")
