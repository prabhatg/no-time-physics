"""Partition the printed Table 2 by field polarity, before giving fields to the forecast."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / "source/table2.csv").open() as f:
    source = list(csv.DictReader(f))
for direction, filename in (("down", "calibration.csv"), ("up", "acquisition.csv")):
    fields = ["run", "B_nT", "gradient_pT_cm", "BT2_nT2"]
    if direction == "down":
        fields.append("ratio")
    with (ROOT / filename).open("w", newline="") as f:
        dest = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        dest.writeheader()
        for row in source:
            if row["direction"] == direction:
                entry = dict(run=row["run"], B_nT=row["B_Hg_nT"],
                             gradient_pT_cm=row["g_z_pT_per_cm"], BT2_nT2=row["mean_Bt2_nT2"])
                if direction == "down":
                    entry["ratio"] = row["R_n_over_Hg"]
                dest.writerow(entry)
