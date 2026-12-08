import csv
import json
from pathlib import Path
from math import pi

P = json.loads(Path("inputs.json").read_text())
ID = Path("experiment.txt").read_text().strip()
ARC = pi/(180*3600)


def cases():
    if ID=="G194":
        return [(f"lens{j+1}","delay") for j in range(len(P["lens_pairs"]))]
    if ID=="G195":
        return [("chronometer","H_km_s_Mpc"),("BAO","DM_over_DH")]
    return [(str(z),ch) for z in P["z"] for ch in
            (P["clock_Gyr"] if ID=="T130" else ["main"])]


def rules():
    if ID=="T130": return ["dust_lambda","dust","linear_rest"]
    if ID=="T131": return ["dust_lambda","dust","zero_drift"]
    if ID=="G193": return ["dust_lambda","dust","empty_beam"]
    if ID=="G194": return ["dust_lambda","dust","mass_sheet"]
    return ["dust_lambda","dust"]


def worlds():
    if ID=="G195": return ["published"]
    return ["dust_lambda",{"G194":"mass_sheet","G193":"empty_beam"}.get(ID,"dust")]


def write(name,rows):
    with open(name,"w",newline="") as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in r.items()})


def read(name):
    with open(name) as f: return list(csv.DictReader(f))
