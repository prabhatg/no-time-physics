"""One remote A-clock observation, captured before making forecasts."""
import argparse
from pathlib import Path
from apparatus import equilibrium,delays,beacon
from common import write,HERE


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    local,halves=delays(equilibrium(6,1),"common")
    record=beacon(6,"A",local,halves)
    write(out,"calibration.csv",[dict(material="A",source_site=6,charge=1,clock_site=6,
        reference_periods=record["remote_ticks"],first=record["first_source_stamp"],last=record["last_source_stamp"])])


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=HERE)
    run(ap.parse_args().out)
