"""Compare held-out records with the immutable forecasts. Preserve rival survivors."""
import argparse
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text())


def readout(row):
    counts=np.array(row["terminal_energy_and_clock_counts"])
    initial=np.array(row["initial_ladder_survey_counts"])
    n=D["issues_per_case"]
    if counts.shape!=(D["battery_levels"],4) or counts.sum()!=n or initial.sum()!=n:
        raise ValueError("missing issues in gate or reference cohort")
    work=np.arange(len(initial))@(counts.sum(axis=1)-initial)/n
    by_clock=counts.sum(axis=0)/n
    return {"signed_work_into_battery":float(work),"ramsey_bright":float(by_clock[2:].sum()),
            "survival":float(by_clock[1::2].sum()),"both_clock_records":float(by_clock[3])}


def main(forecast,raw):
    ret={}
    exact=D["deterministic_tolerance"]
    for name,f in forecast.items():
        r=raw[name]
        observed=readout(r)
        channels=list(observed)
        bounds={key:D["signed_work_tolerance"] if key=="signed_work_into_battery"
                else D["reader_probability_tolerance"] for key in channels}
        model_results={}
        for model,center in f.items():
            model_results[model]={c: abs(observed[c]-center[c])<=bounds[c] for c in channels}
        center=f["retained"]
        model_results["mean_gate_only"]={"signed_work_into_battery":
            abs(observed["signed_work_into_battery"]-center["signed_work_into_battery"])<=bounds["signed_work_into_battery"],
            "ramsey_bright":abs(observed["ramsey_bright"]-center["mean_only_ramsey"])<=bounds["ramsey_bright"],
            "survival":abs(observed["survival"]-center["mean_only_survival"])<=bounds["survival"],
            "both_clock_records":abs(observed["both_clock_records"]-center["mean_only_ramsey"]*center["mean_only_survival"])<=bounds["both_clock_records"]}
        exact_err=max(abs(center[k]-r["expected"][k]) for k in r["expected"])
        exact_err=max(exact_err,max(abs(np.array(center["terminal_level_probabilities"])-r["terminal_battery_probs"])))
        ret[name]={"observed_per_issue":observed,"absolute_bounds":bounds,"inside_by_model":model_results,
                   "max_absolute_exact_difference":exact_err,"exact_candidate_pass":bool(exact_err<=exact),
                   "ledger_balance_pass":bool(max(abs(r["mean_energy_balance_error"]),r["energy_commutator_max"],r["unitarity_error"])<=exact)}
    return ret


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--forecasts",type=Path,default=HERE/"forecasts.json")
    p.add_argument("--raw",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.write_text(json.dumps(main(json.loads(a.forecasts.read_text()),json.loads(a.raw.read_text())),indent=2)+"\n")
