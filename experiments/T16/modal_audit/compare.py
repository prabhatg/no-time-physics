"""Compare all per-route, per-rate complex near/far click entries to a primary table."""
import argparse
import csv
from pathlib import Path


def load_reference(path, default_rate):
    with path.open() as inp:
        table = {}
        for row in csv.DictReader(inp):
            # The two checkpoint exporters use the same physical row/column labels.
            region = row.get("class") or row.get("region") or row.get("channel")
            key = (row["route"], float(row.get("kappa", default_rate)), region, row["row"], row["col"])
            if key in table:
                raise ValueError(f"Duplicate primary key {key}")
            table[key] = complex(float(row["real"]),float(row["imag"]))
        return table


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--modal", type=Path, required=True)
    parser.add_argument("--default-rate", type=float, default=.5)
    args = parser.parse_args()
    primary = load_reference(args.primary, args.default_rate)
    modal = load_reference(args.modal, args.default_rate)
    if not modal or not set(modal)<=set(primary):
        raise ValueError("Missing primary counterpart for an independent result.")
    worst = max(abs(v-primary[k]) for k,v in modal.items())
    print(f"{len(modal)} complex entries compared; maximum error {worst:.6g}.")
    if worst>=1e-8:
        raise RuntimeError("Agreement exceeds the independent numerical comparison tolerance.")


if __name__ == "__main__":
    main()
