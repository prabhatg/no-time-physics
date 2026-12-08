"""Bench cal run. No held-out cases are numerically propagated here."""
import argparse
from pathlib import Path
from tables import read, write
from nullsolve import shot


def main(inputs, out):
    case = read(inputs / "cases.csv")[0]
    assert (case["case"], case["arm"]) == ("calibration", "x")
    rows = [shot(case, "tensor", eta, 48) for eta in (-1, -0.5, 0, 0.5, 1)]
    write(out / "calibration.csv", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path, default=Path(__file__).parent)
    parser.add_argument("--out", type=Path, default=Path("."))
    args = parser.parse_args()
    main(args.inputs, args.out)
