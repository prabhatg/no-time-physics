"""CLI for the frozen prediction and for acquisition, including missing records."""
import csv
import json
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

config = json.loads(Path("design.json").read_text())
key = config["key"]
if config["batch"] <= 155:
    from wave_model import reading as read
elif config["batch"] == 156:
    from sky_model import directional as read
else:
    from sky_model import echo as read, clockrun


def csvfile(path, records):
    with open(path, "w", newline="") as f:
        w=csv.DictWriter(f,fieldnames=records[0])
        w.writeheader()
        w.writerows(records)


def forecast():
    rows = []
    for c in config["cases"]:
        rows.append(dict(case=c["label"],candidate=read(key,c,"analytic",0),rival=read(key,c,"rival",0)))
    csvfile("forecasts.csv",rows)


def score():
    with open("forecasts.csv") as f:
        forecasts = list(csv.DictReader(f))
    rows = []
    for c, fr in zip(config["cases"], forecasts,strict=True):
        assert c["label"]==fr["case"]
        status="returned"
        details={}
        if config["batch"]<=155:
            from wave_model import propagate
            details["evaluator_flat_frame_exit_state"]=propagate(c["marker"],c["pulses"],192)
        if config["batch"]==156:
            from sky_model import evolve
            details["evaluator_terminal_state"]=evolve(c,192)
        if config["batch"]==157:
            if c["record_capacity"] < c["laps"]:
                status="exhausted"
            else:
                times=clockrun(c,c["axis"],"measured",192,key=="matched")
                details.update(reflection=times[0],arrival=times[1],marked_span=times[2])
                if key=="matched":
                    b=clockrun(c,(c["axis"]+1)%3,"measured",192,True)
                    details.update(other_reflection=b[0],other_arrival=b[1],other_span=b[2])
                if times[1]>c["gate"]:
                    status="missed"
        r=dict(fr,status=status,measured="",signed_candidate="",signed_rival="",refinement="",instrument=json.dumps(details,sort_keys=True))
        if status=="returned":
            fine=read(key,c,"measured",192)
            coarse=read(key,c,"measured",96)
            r.update(measured=fine,signed_candidate=float(fr["candidate"])-fine,signed_rival=float(fr["rival"])-fine,refinement=fine-coarse)
        rows.append(r)
    csvfile("scores.csv",rows)
    good=[r for r in rows if r["status"]=="returned"]
    def maxe(col): return max(abs(r[col]) for r in good)
    worst=max(good,key=lambda r:abs(r["signed_rival"]))
    tol=config["tolerance"]
    summary=dict(issued=len(rows),returned=len(good),missed=sum(r["status"]=="missed" for r in rows),exhausted=sum(r["status"]=="exhausted" for r in rows),candidate_pass=sum(abs(r["signed_candidate"])<=tol for r in good),rival_pass=sum(abs(r["signed_rival"])<=tol for r in good),candidate_error=maxe("signed_candidate"),rival_error=maxe("signed_rival"),refinement=maxe("refinement"),witness=worst["case"],witness_rival=worst["rival"],witness_observed=worst["measured"],witness_signed=worst["signed_rival"])
    Path("summary.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    scale=max(maxe("signed_rival"),maxe("signed_candidate"),tol)
    h=75+len(good)*26
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="{h}" viewBox="0 0 700 {h}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="12"><text x="12" y="20">Prediction minus reading ({escape(config["units"])}). Blue candidate, red rival.</text><text x="170" y="42">−{scale:.4g}</text><text x="405" y="42">0</text><text x="625" y="42">+{scale:.4g}</text>']
    for i,r in enumerate(good):
        y=64+26*i
        svg.append(f'<text x="12" y="{y}">{escape(r["case"])}</text><line x1="175" y1="{y}" x2="645" y2="{y}" stroke="#ddd"/>')
        for color,k,dy in [("#0077aa","signed_candidate",-3),("#b23431","signed_rival",3)]:
            svg.append(f'<circle cx="{410+230*r[k]/scale:.5f}" cy="{y+dy}" r="3" fill="{color}"/>')
    Path("figure.svg").write_text("".join(svg)+"</g></svg>\n")

if __name__=="__main__":
    if sys.argv[1]=="freeze": forecast()
    elif sys.argv[1]=="score": score()
    else: raise ValueError(sys.argv[1])
