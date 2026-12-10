#!/usr/bin/env python3
"""Project only calibration columns 1--10 from the archived source."""
import csv
import hashlib
import io
import pathlib
import sys

EXPECTED = "771244b3ea98819588149f3ba559158e07f8afac9fd1c398041a15fe267ffec7"
HEADER = ["measurement_id", "q_z", "u_q_z", "a_x", "u_a_x", "a_y", "u_a_y", "a_z", "u_a_z", "voltage_vector_prefactor"]

def project(path):
    raw = pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("source checksum mismatch")
    rows = []
    for line in raw.decode("utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) < 10:
            raise SystemExit("short source row")
        rows.append([x.strip() for x in fields[:10]])
    if [int(r[0]) for r in rows] != list(range(1, 8)):
        raise SystemExit("expected all seven ordered rows")
    out = io.StringIO(newline="")
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(rows)
    return out.getvalue()

if __name__ == "__main__":
    sys.stdout.write(project(sys.argv[1]))
