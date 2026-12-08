"""Public fixture wiring, meter conventions and interchange formats."""
import csv
import json
import math
from pathlib import Path

EID = Path("id.txt").read_text().strip()
WORLDS = {"T142": ("live", "isolated"), "T143": ("live", "priority"),
          "T144": ("live", "quenched"), "G206": ("live", "isolated"),
          "G207": ("live", "isolated")}[EID]
ROUTES = {"opal": (5, 2, (-1, -1, 1, 1, -1)), "indigo": (7, 3, (-1, -1, 1, -1, 1, 1, -1))}
DETECTORS = ("encounter", "courier")
HORIZON = 7
GATE = 1e-6
FIELDS = "home bypass blank timeout ax ay bx by ex ey hx hy entries missed missed_launches fired armed pointer race_work drive reset_heat cycle store_loss bond_gain bond_heat open rod resistance".split()
FLD = {key: i for i, key in enumerate(FIELDS)}


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2)+"\n")


def read_json(path):
    return json.loads(Path(path).read_text())


def table(path, rows):
    with Path(path).open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: format(v, ".12g") if isinstance(v, float) else v for k,v in row.items()})


def read_csv(path):
    with Path(path).open() as f:
        return list(csv.DictReader(f))


def meter_row(world, route, detector, receipt, values):
    return dict(world=world,route=route,detector=detector,receipt=receipt,**dict(zip(FIELDS,map(float,values))))
