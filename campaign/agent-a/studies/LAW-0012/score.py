"""Read terminal clocks and signed ledgers on the issued denominator."""
from pathlib import Path
import json
import argparse
import numpy as np

HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text())


def score(obs, forecasts):
    scored={}
    for name,row in obs.items():
        n=row["issued"]
        cells=np.array(row["terminal_phase_by_dead_alive"])/n
        surv=float(cells[:,1].sum())
        fit=forecasts["cases"][name]
        checks={}
        rotor=cells.sum(axis=1)
        marks=(row["clockwise_marks"]-row["counterclockwise_marks"])/n
        for model in ("ordered_races","single_rotor_equivalence"):
            f=fit[model]
            err=float(np.abs(cells-np.array(f["phase_by_dead_alive"])).max())
            checks[model]={"cell_max_abs":err,"cells_pass":err<=D["cell_bound"],
                "rotor_pass":bool(max(abs(rotor-f["phase_probs"]))<=D["cell_bound"]),
                "survival_pass":abs(surv-f["survival"])<=D["cell_bound"],
                "mean_stage_pass":abs(row["total_stage_quanta"]/n-f["mean_stages"])<=D["mean_exchange_bound"],
                "mean_rotor_net_pass":abs(marks-f["mean_signed_rotor_fwd_minus_rev"])<=D["mean_exchange_bound"]}
        exact_err=float(np.abs(np.array(row["exact_cell_law"])-fit["nominal_apparatus_expectation"]["phase_by_dead_alive"]).max())
        if row["missed"] or np.array(row["terminal_phase_by_dead_alive"]).sum()!=n or sum(row["by_K"].values())!=n:
            raise ValueError("incomplete issue census")
        scored[name]={"rotor":rotor.tolist(),"live":surv,"signed_rotor_marks_per_issue":marks,
            "stage_marks_per_issue":row["total_stage_quanta"]/n,"checks":checks,
            "max_nominal_algebra_error":exact_err,"exact_check_pass":exact_err<=D["algebra_tolerance"]}
    return scored


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--raw",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    output=score(json.loads(a.raw.read_text()),json.loads((HERE/"forecasts.json").read_text()))
    a.out.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n")
