#!/usr/bin/env python3
import json
import pathlib
import sys
from fit_raw_shifts import extract

root=pathlib.Path(__file__).resolve().parent
saved=json.loads((root/"raw-fit-roots.json").read_text())
fresh=extract(sys.argv[1])
assert saved["source_sha256"]==fresh["source_sha256"]
assert len(saved["rows"])==len(fresh["rows"])==7
for a,b in zip(saved["rows"],fresh["rows"]):
    assert a["measurement_id"]==b["measurement_id"]
    for key in ("root_mhz","root_stat_mhz"):
        assert abs(a[key]-b[key]) < 1e-9, (key,a[key],b[key])
    assert abs(a["chi2"]-b["chi2"]) < 1e-6, (a["chi2"],b["chi2"])
    assert a["dof"]==b["dof"] and a["points"]==b["points"]
print("PASS: seven independent raw-record roots reproduce within 1e-9")
