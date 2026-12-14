"""Register the first reported response and all bulk intervals."""
import argparse
import json
from pathlib import Path

from numerics import dump


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("predictions",type=Path)
    p.add_argument("register",type=Path)
    args=p.parse_args()
    f=json.loads(args.predictions.read_text())
    dump(args.register,{"first_boundary":{key:case["observations"]["1"] for key,case in f["boundary"].items()},
                        "bulk":f["spectrum"],
                        "ground_first_mode":{key:{"left_variance":c["matrix"][0][0],"radius":c["radius"]}
                                             for key,c in f["ground"].items()}})
