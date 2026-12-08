"""Secondary unit convention only. Baseline one-tile G92 return counts read from source."""
from pathlib import Path
from fractions import Fraction as F
import argparse
from predict import write
import csv

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("--out",type=Path,required=True)
out=ap.parse_args().out
with (here/"G92_standards.csv").open() as source:
    rows=list(csv.DictReader(source))
result=[]
for r in rows:
    # Convention: G98 h=1 is one reference tile, c takes one G98 time unit per tile.
    # That G98 time unit corresponds to one half of the G92 source-free round trip.
    ticks_rt=int(r["returned"])-int(r["emitted"])
    ticks_field_step=F(ticks_rt,4) # half-traverse per update
    result.append(dict(material=r["material"],nonce=r["nonce"],inherited_return_ticks=ticks_rt,
                       mean_clock_ticks_per_G98_full_step=ticks_field_step,
                       ticks_for_six_steps=6*ticks_field_step))
write(out,"axis_units.csv",result)
