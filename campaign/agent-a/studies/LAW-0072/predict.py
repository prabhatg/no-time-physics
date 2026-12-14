"""Direct port-and-hub equations for a compliant junction."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

PORTS = ("source", "left", "right")


def witness(records):
    by_parent = {row[1]: row for row in records}
    if len(by_parent) != len(records) or len({row[0] for row in records}) != len(records):
        raise ValueError("Duplicate event or ambiguous predecessor")
    parent = None
    for _ in records:
        tag, _, incident = by_parent[parent]
        yield tag, incident
        parent = tag
    if parent in by_parent:
        raise ValueError("Cyclic witness")


def energy(packets, inertias):
    return sum(p*p/(2*i) for p,i in zip(packets, inertias, strict=True))


def observe(momentum, inertia, scale, phase_gain, decay_gain):
    field_energy = momentum**2 / (2*inertia)
    progress = -scale * field_energy
    common = 2*scale*field_energy
    odd = -4*scale*momentum
    return list(map(str, (momentum, field_energy, progress*phase_gain, progress*decay_gain,
                          common+odd, common-odd)))


def predict_case(case, fixture):
    z_s, z = map(F, case["port_inertias"])
    masses = (z_s, z, z)
    i = F(case["hub_inertia"])
    stiffness = F(case["coupon"]["torque"]) / F(case["coupon"]["angle"])
    gains = [F(fixture[key]) for key in ("scale", "phase_gain", "hazard_gain")]
    twist = F(case["initial_twist"])
    j_l = j_r = F(0)
    records = list(witness(case["records"]))
    pending_e = sum(energy(incoming, masses) for _,incoming in records)
    pending_p = sum(sum(incoming) for _,incoming in records)
    initial = list(map(str,(pending_p, pending_e+stiffness*twist**2/2)))
    outputs, rival = {}, {}
    delivered_e = delivered_p = F(0)
    diagonal = 2*i + 2*z + (z_s+stiffness)/2
    cross = (z_s-stiffness)/2
    determinant = diagonal**2 - cross**2
    if determinant <= 0:
        raise ValueError("Nonpositive junction determinant")
    reflect = 4*z/(2*i+2*z+stiffness)-1
    for mark, incident in records:
        p_s, p_l, p_r = map(F, incident)
        drive_l = 2*j_l + 2*p_l + p_s - stiffness*twist
        drive_r = 2*j_r + 2*p_r + p_s + stiffness*twist
        w_l = (diagonal*drive_l - cross*drive_r)/determinant
        w_r = (diagonal*drive_r - cross*drive_l)/determinant
        w_s = (w_l+w_r)/2
        packets = (2*z_s*w_s-p_s, 2*z*w_l-p_l, 2*z*w_r-p_r)
        j_l, j_r = 2*i*w_l-j_l, 2*i*w_r-j_r
        twist += w_l-w_r
        pending_e -= energy(incident, masses)
        pending_p -= sum(incident)
        delivered_e += energy(packets, masses)
        delivered_p += sum(packets)
        outputs[mark] = {
            "stores": list(map(str, (j_l, j_r, twist))),
            "budget": list(map(str, (pending_p+delivered_p+j_l+j_r,
                                    pending_e+delivered_e+energy((j_l,j_r),(i,i))+stiffness*twist*twist/2))),
            "outgoing": {port: observe(q, mass, *gains)
                         for port,q,mass in zip(PORTS, packets, masses, strict=True)},
        }
        rival[mark] = str(reflect*(p_l-p_r))
    return {"order": [tag for tag, _ in records], "observations": outputs,
            "memoryless": rival, "initial_budget": initial}


def predict(public):
    reports, matches = {}, 0
    for case in public["cases"]:
        call = predict_case(case, public["fixture"])
        matches += call == predict_case({**case, "records": case["records"][::-1]}, public["fixture"])
        reports[case["id"]] = call
    return {"cases": reports, "presentation_matches": matches}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    result = predict(json.loads(args.public.read_text()))
    with args.predictions.open("x") as out:
        json.dump(result, out, sort_keys=True, separators=(",", ":"), allow_nan=False)
        out.write("\n")
