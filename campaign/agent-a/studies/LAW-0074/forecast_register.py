"""Register sampled boundary forecasts and the exact modal half-traces."""

import argparse
import json
from pathlib import Path


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("predictions",type=Path)
    p.add_argument("register",type=Path)
    args=p.parse_args()
    forecasts=json.loads(args.predictions.read_text())
    register={
        "boundary":{key:{r:{"first":trial[r]["data"]["1"],"last":trial[r]["data"]["4"]}
                         for r in ("1","8")} for key,trial in forecasts["boundaries"].items()},
        "spectral_half_trace":forecasts["spectrum"],
    }
    with args.register.open("x") as out:
        json.dump(register,out,sort_keys=True,separators=(",",":"))
        out.write("\n")
