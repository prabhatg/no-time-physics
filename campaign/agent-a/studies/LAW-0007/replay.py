"""Rebuild the finite table and integer observations in a fresh output directory."""
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
os.environ["OPENBLAS_NUM_THREADS"] = "1"


def compare(x,y):
    if isinstance(x,dict):
        assert x.keys() == y.keys()
        for k in x:
            compare(x[k], y[k])
    elif isinstance(x,list):
        assert len(x) == len(y)
        for a,b in zip(x,y):
            compare(a,b)
    elif isinstance(x,float):
        assert math.isclose(x,y,abs_tol=1e-12,rel_tol=0), (x,y)
    else:
        assert x == y, (x,y)


with TemporaryDirectory(prefix="law0007-") as out:
    dest = Path(out)
    for program, inputs, name in (("forecast.py",[],"forecasts.json"),
                                   ("apparatus.py",[],"issued.json"),
                                   ("score.py",[dest/"issued.json"],"scores.json"),
                                   ("formal.py",[],"formal.log")):
        with (dest/name).open("w") as fd:
            subprocess.run([sys.executable,root/program,*inputs],stdout=fd,check=True)
        if name.endswith(".json"):
            compare(json.loads((root/name).read_text()),json.loads((dest/name).read_text()))
            print("PASS",name)
        else:
            assert (dest/name).read_text().splitlines()[1:] == ["unsat"]*3
            print("PASS",name,": three finite algebraic counterexample queries")
    subprocess.run([sys.executable,root/"figure.py",dest/"figure.svg"],check=True)
    if (dest/"figure.svg").read_bytes() == (root/"figure.svg").read_bytes():
        print("PASS figure.svg (byte identical)")
    else:
        print("FIGURE renderer output differs from the archived SVG")
