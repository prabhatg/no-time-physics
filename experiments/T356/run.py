from pathlib import Path
import csv, importlib, json, sys
from html import escape

config=json.loads(Path("study.json").read_text())
model=importlib.import_module("model")

def table(name, records):
    records=list(records)
    with open(name,"w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)

def fmt(v):
    return f"{v:.8g}"

def chart(scores):
    values=[r[k] for r in scores for k in ("prediction","evaluator","alternative")]
    span=max(abs(x) for x in values) or 1.
    scale=180/span
    height=111+28*len(scores)
    pieces=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 710 {height}" role="img"><title>{escape(config["title"])}</title><rect width="100%" height="100%" fill="white"/>',
            f'<text x="12" y="20" font-family="sans-serif" font-size="14">{escape(config["title"])}</text>',
            '<text x="12" y="43" font-family="sans-serif" font-size="12">Blue circle: prediction · black tick: evaluator · orange square: rival</text>',
            f'<path d="M390 55v{height-95}" stroke="#ccc"/>']
    for i,row in enumerate(scores):
        y=67+28*i
        pieces.append(f'<text x="12" y="{y+4}" font-family="sans-serif" font-size="13">{escape(str(row["case"]))}</text>')
        x,xobs,xa=[390+row[k]*scale for k in ("prediction","evaluator","alternative")]
        pieces.append(f'<rect x="{xa-3:.4f}" y="{y-3}" width="6" height="6" fill="#cc661d"/><circle cx="{x:.4f}" cy="{y}" r="5" fill="none" stroke="#156290"/><path d="M{xobs:.4f} {y-5}v10" stroke="#222"/>')
    for i in (-1,0,1):
        pieces.append(f'<text x="{390+180*i}" y="{height-13}" text-anchor="middle" font-size="12">{fmt(i*span)} {escape(config["unit"])}</text>')
    Path("figure.svg").write_text("".join(pieces)+"</svg>\n")

def run():
    ledgers=[]; scores=[]
    with open("forecast.csv") as f:
        frozen={r["case"]:(float(r["physical_prediction"]),float(r["physical_alternative"])) for r in csv.DictReader(f)}
    for ledger,row in model.rows(config["axis"]):
        ledger=dict(ledger)
        row=dict(row)
        forecast,rival=frozen[row["case"]]
        if "physical_observation" in row:
            assert forecast==row["physical_prediction"] and rival==row["physical_rival"]
        else:
            assert forecast==row["prediction"] and rival==row["alternative"]
            row["prediction"],row["alternative"]=forecast,rival
        row.update(candidate_error=row["prediction"]-row["evaluator"],
                   rival_error=row["alternative"]-row["evaluator"],
                   refinement_error=row["coarse"]-row["evaluator"])
        ledgers.append(ledger);scores.append(row)
    table("paths.csv",ledgers); table("scores.csv",scores)
    chart(scores)
    worst=max(abs(r["candidate_error"]) for r in scores)
    alt=max(abs(r["rival_error"]) for r in scores)
    convergence=max(abs(r["refinement_error"]) for r in scores)
    unit=config["unit"]
    tol=config["threshold"]
    ns=len(scores)
    success=sum(abs(r["candidate_error"]) <= tol for r in scores)
    rivalpassed=sum(abs(r["rival_error"]) <= tol for r in scores)
    worstrow=max(scores,key=lambda r:abs(r["rival_error"]))
    extent=[min(r["evaluator"] for r in scores),max(r["evaluator"] for r in scores)]
    numeric=f'Evaluator readings span {fmt(extent[0])} to {fmt(extent[1])} {unit}. At the frozen {fmt(tol)} {unit} threshold the candidate passes {success}/{ns} cases and the rival {rivalpassed}/{ns}.'
    fstring=(f'{numeric} The largest absolute candidate residual is {fmt(worst)} {unit}. '
             f'The largest absolute rival residual is {fmt(alt)} {unit} on {worstrow["case"]} '
             f'(predicted {fmt(worstrow["alternative"])}, observed {fmt(worstrow["evaluator"])}). '
             f'Maximum coarse-to-fine change is {fmt(convergence)} {unit}.')
    if "physical_observation" in scores[0]:
        row=scores[0]
        fstring=(f'Published reading {fmt(row["physical_observation"])} {row["physical_unit"]}. '
                 f'The candidate predicts {fmt(row["physical_prediction"])} with combined residual uncertainty '
                 f'{fmt(row["sigma"])} {row["physical_unit"]} (signed residual {fmt(row["prediction"])} σ); '
                 f'the alternative predicts {fmt(row["physical_rival"])} with combined residual uncertainty '
                 f'{fmt(row["rival_sigma"])} {row["physical_unit"]} (signed residual {fmt(row["alternative"])} σ). '
                 f'The absolute 2σ score is {success}/1 for the candidate and {rivalpassed}/1 for the alternative. '
                 f'Changing the integration grid shifts the candidate pull by {fmt(convergence)} σ.')
    additional=config.get("measurement_note","")
    report=(f'# {config["id"]} · {config["title"]}\n\n{fstring}\n\n{config["accounting"]}\n\n'
            f'{config["interpretation"]}\n\n{config["supplied"]}\n\n{additional}\n\n'
            'The signed readings, predictions, rival and refinement are in [scores.csv](scores.csv). '
            'The preparations and source inventory are in [paths.csv](paths.csv). '
            '[Frozen comparison](protocol.md) · [Forecast](forecast.md) · [Figure](figure.svg)\n')
    Path("result.md").write_text(report)
    Path("summary.json").write_text(json.dumps(dict(finding=fstring,passed=success,cases=ns,
         rival_passed=rivalpassed,worst=worst,alt=alt,refinement=convergence),indent=2)+"\n")
if __name__=="__main__": run()
