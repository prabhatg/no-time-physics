"""Change in two independent endpoint readings from explicit transported capsules."""
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parent
load = lambda f: json.loads((root / f).read_text())
d = load("design.json")
raw = load("upstream/raw.json")
source = load("upstream/design.json")
ap = d["apparatus"]
light_speed = d["c"]


def source_work(case):
    counts = Counter()
    for compressed, count in raw[case["routing"]]:
        # Decode slot in the original issued record; no published work mean is used.
        issue_pair, _endpoint = divmod(compressed, 27)
        code = divmod(issue_pair, 36)[case["slot"]-1]
        output_bit = code % 2
        input_bit = (code // 2) % 2
        address = code // 12
        work = source["bank_gap_kBT"][address] * (input_bit-output_bit)
        if case.get("signed_weight") and work > 0:
            work = 0.
        counts[work] += count
    return counts


def state(case, work, theta):
    fixed = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]], dtype=float)*d["radius_a"]
    if case["turn"] == "reverse_axes":
        fixed = fixed[:,[1,0,2]]
    rotation = np.array([[math.cos(theta),-math.sin(theta),0],
                         [math.sin(theta),math.cos(theta),0],[0,0,1]])
    centres = np.vstack([fixed,fixed @ rotation.T])
    masses = np.full(len(centres),ap["station_rest_mass"])
    packet = work/light_speed**2
    # With inert ballast the same pair of positive/negative mass *changes* is realized
    # by transferring matter with this mass; every capsule's total mass remains positive.
    masses[:2] -= packet
    masses[4:6] += packet
    if min(masses) <= 0 or np.linalg.norm(masses @ centres)>1e-14:
        raise ValueError("Invalid endpoint mass or center-of-energy ledger")
    if abs(masses.sum()-8*ap["station_rest_mass"]) > 1e-13:
        raise ValueError("Unclosed mass ledger")
    return centres, masses


def potential(point, centres, masses):
    return -ap["G"] * np.sum(masses / np.linalg.norm(centres-point,axis=1))


def read(case, work, step):
    turn = math.pi if case["turn"]=="half" else math.pi/2
    # Intermediate snapshots verify the total mass and first moment at the order modeled.
    for theta in np.linspace(0,turn,9):
        state(case,work,theta)
    endpoint = state(case,work,turn)
    tare = state(case,0,turn)
    def difference(point):
        return potential(point,*endpoint) - potential(point,*tare)
    rates, accels = [], []
    for direction in np.eye(3)[:2]:
        radius = case["r"]*d["radius_a"]
        rates.append(difference(radius*direction) / light_speed**2)
        # An ephemeral infinitesimal free-fall witness reads outward acceleration.
        hi = difference((radius+step)*direction)
        lo = difference((radius-step)*direction)
        accels.append(-(hi-lo)/(2*step))
    return np.array([rates[0]-rates[1], accels[0]-accels[1]])


results = {}
for case in d["cases"]:
    counts = source_work(case)
    n = sum(counts.values())
    ensemble = []
    for step in (ap["probe_step"],ap["probe_refinement"]):
        ensemble.append(sum(count*read(case,w,step) for w,count in counts.items()) / n)
    tick = np.array([ap["frequency_fraction_resolution"],ap["acceleration_resolution"]])
    results[case["id"]] = {"issued": n, "missing": 0, "frequency_and_acceleration": (np.rint(ensemble[1]/tick)*tick).tolist(),
                           "refinement_delta": (ensemble[1]-ensemble[0]).tolist(),
                           "source_work_multiplicities": sorted(counts.items())}
(root / "readings.json").write_text(json.dumps(results,indent=2)+"\n")
