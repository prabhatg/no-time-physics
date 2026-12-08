"""Prepare the one short-fixture synthetic frequency count, without any held run."""
import math, json
from common import PAR, write_csv

p = PAR["calibration"]
field_at_sheet = 4 * p["strength"] * p["sheet_position"] * (1 - p["sheet_position"]/p["length"])
count = round(p["reference_cycles"] * math.exp(-json.load(open("device.json"))["source_coupling"] * field_at_sheet))
write_csv("calibration.csv", ["reference_cycles", "interior_cycles", "field_at_sample"],
          [dict(reference_cycles=p["reference_cycles"], interior_cycles=count,
                field_at_sample=field_at_sheet)])
