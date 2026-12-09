"""Inspect frozen tests, readout covariance and the settings where rival fates survive."""
import argparse,json
from pathlib import Path
import numpy as np
B=Path(__file__).resolve().parent
D=json.loads((B/"design.json").read_text())


def main(raw,fc):
    out={}
    for name,r in raw.items():
        c=D["cases"][name]
        counts=np.array(r["terminal_counts_A_B_escapeA_escapeB"])
        tomo=np.array(r["tomography_plus_minus_empty"])
        if counts.sum()!=D["issued_per_case"] or tomo.sum()!=D["tomography_per_case"] or r["missed"]:
            raise ValueError("incomplete case")
        p=counts/counts.sum()
        rates=fc["rates"]
        gamma=0 if c["gamma"]=="off" else rates[c["gamma"]]
        conversion=-gamma*rates["g"]*c["g_factor"]/(rates["stop"]*c.get("stop_factor",1))
        W=float(conversion*(float(tomo[0])-tomo[1])/tomo.sum())
        bound=D["strong_work_tolerance_energy_units"] if c["gamma"]=="strong" else D["work_tolerance_energy_units"]
        f=fc["cases"][name]
        checks={}
        for model in ["candidate","monitor_blind","classical_hop_at_reference_gate"]:
            seq=f[model] if model=="classical_hop_at_reference_gate" else f[model]["fate_A_B_escapeA_escapeB"]
            diff=float(max(abs(np.asarray(seq)-p)))
            checks[model]={"max_cell_error":diff,"all_fates_inside":diff<=D["cell_tolerance"]}
            if model!="classical_hop_at_reference_gate":
                checks[model]["work_inside"]=abs(W-f[model]["measurement_work_in"])<=bound
        nom=f["nominal"]
        ledger=r["integrated_energy_ledger"]
        exact=max([max(abs(np.array(r["nominal_terminal_probabilities"])-nom["fate_A_B_escapeA_escapeB"])),
                   abs(ledger["balance"])]+[abs(nom[k]-ledger[k]) for k in ("measurement_work_in","reservoirA_energy_out","reservoirB_energy_out","stored_terminal_energy")])
        out[name]={"terminal_per_issue":p.tolist(),"work_inferred":W,"work_tolerance":bound,"models":checks,
                   "nominal_exact_max_error":float(exact),"nominal_pass":bool(exact<=D["exact_tolerance"])}
    b=lambda k:out[k]["terminal_per_issue"][1]
    diff=[b("detuned_off")-b("detuned_mid"),b("detuned_strong")-b("detuned_mid")]
    return {"cases":out,"detuned_flanks_minus_middle":diff,"monotone_class_excluded_by_frozen_bands":bool(min(diff)>2*D["cell_tolerance"])}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--raw",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    res=main(json.loads(a.raw.read_text()),json.loads((B/"forecasts.json").read_text()))
    a.out.write_text(json.dumps(res,indent=2,allow_nan=False)+"\n")
