"""Account for retained source labels and mechanical energy per issued shuttle."""
import csv
import json
from pathlib import Path

here = Path(__file__).parent
s = json.loads((here / "settings.json").read_text())
r = json.loads((here / "records.json").read_text())
total = s["N_per_program"]
rows = []
for label, name in (("unmarked","unmarked_source_joint"),("intact","intact_source_joint"),("shuffled","shuffled_controller_joint")):
    for cell, count in enumerate(r[name]):
        p, q = cell % 2, cell // 2
        flights = r["flight_ledger"]
        E = [f["drive_work"] for f in flights]
        state = flights[p+q]
        rows.append({"program":label,"port_bit":p,"controller_recoil_bit":q,"issues":count,
                     "base_work":E[0],"port_drive_work":E[p]-E[0],"recoil_drive_work":E[p+q]-E[p],
                     "field_work_to_turn":state["field_work_to_turn"],"field_work_home":state["field_work_after_turn"],
                     "brake_heat":state["brake_heat"],"capture_shuttle_p":state["p_capture"],
                     "source_label_meaning":"reindexed from original source buffer" if label=="shuffled" else "physical terminal recoil of that issue"})
with (here/"energy.csv").open("w") as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
# Count the source buffer once despite its two output programs.
reset = {"source_buffers":{}, "controller_heat_per_erased_bit":s["reset_heat_per_bit"]}
for program, name in (("unmarked","unmarked_source_joint"), ("marked","intact_source_joint")):
    n01, n11 = r[name][2:]
    reset["source_buffers"][program] = {"issues":total,"source_angular_impulse_in_hbar":-n01-n11,
        "repolarization_angular_impulse_in_hbar":n01+n11,
        "source_idle_energy_change":0,"records_erased_once":total,
        "erasure_heat":2*total*s["reset_heat_per_bit"],
        "marker_reset_work":"unspecified in the apparatus model"}
(here/"reset.json").write_text(json.dumps(reset,indent=2)+"\n")
