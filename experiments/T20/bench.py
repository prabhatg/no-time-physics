"""Separate simulated benches. Output only the measured values seen by the predictor."""
import csv
from fractions import Fraction as F
from pathlib import Path


def write_bench(path):
    rows = []
    for name, c, s in (("A",F(4,5),F(3,5)), ("B",F(12,13),F(5,13))):
        # A positive isolated contact sends |S> to c|S> - i s|j>.
        rows.append((name, s*s, 2*s*c, ""))
    re, im = F(3,5), F(4,5)
    # P(+) for the reference arm shift β is |1+exp(iβ)z|²/4.
    for name, x, y in (("empty_real",re,im),("empty_minus_quarter",im,-re)):
        rows.append((name, "", "", ((1+x)**2 + y*y)/4))
    with path.open("w",newline="") as stream:
        writer = csv.writer(stream,lineterminator="\n")
        writer.writerow(("calibration","population","signed_Q","P_plus"))
        writer.writerows(rows)


if __name__ == "__main__":
    write_bench(Path(__file__).resolve().parent / "calibration.csv")
