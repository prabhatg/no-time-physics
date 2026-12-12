"""Select the first four frozen port observations without opening the vault."""

import argparse
import json
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions",type=Path)
    parser.add_argument("register",type=Path)
    args = parser.parse_args()
    forecast = json.loads(args.predictions.read_text())
    report = {
        "columns":["momentum","energy","phase_delta","log_survival_delta","plus_x_angle","minus_x_angle"],
        "cases":{case_id:[{"mark":tag,"ports":case["observations"][tag]["ports"]}
                           for tag in case["order"][:4]] for case_id,case in forecast["cases"].items()},
    }
    with args.register.open("x") as out:
        json.dump(report,out,sort_keys=True,separators=(",",":"))
        out.write("\n")
