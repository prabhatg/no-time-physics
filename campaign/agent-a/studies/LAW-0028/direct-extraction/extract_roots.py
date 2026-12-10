#!/usr/bin/env python3
"""Directly project the seven published root and uncertainty columns."""
import hashlib
import json
import pathlib
import sys

EXPECTED = "771244b3ea98819588149f3ba559158e07f8afac9fd1c398041a15fe267ffec7"

def extract(path):
    raw = pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("source checksum mismatch")
    rows=[]
    for line in raw.decode().splitlines():
        if not line or line.startswith("#"):
            continue
        f=[x.strip() for x in line.split("\t")]
        rows.append({"measurement_id":int(f[0]), "zero_crossing_mhz":float(f[10]),
                     "stat_mhz":float(f[11]), "thermal_sys_mhz":float(f[12])})
    if [r["measurement_id"] for r in rows] != list(range(1,8)):
        raise SystemExit("requires rows 1..7")
    return {"rows":rows,"source_sha256":EXPECTED,"method":"direct columns 11-13 projection"}

if __name__ == "__main__":
    print(json.dumps(extract(sys.argv[1]),sort_keys=True,indent=2))
