"""Generate opaque local event chains and a separate modal benchmark."""

import argparse
import json
import random
from fractions import Fraction as F
from pathlib import Path

SEED = 721207
SCALE = F(1, 8192 * 16)
PORTS = ("source", "left", "right")
FIXTURE = {"scale": str(SCALE), "phase_gain": "7/4", "hazard_gain": "9/8"}


def dump(path, content):
    with path.open("x") as out:
        json.dump(content, out, sort_keys=True, separators=(",", ":"), allow_nan=False)
        out.write("\n")


def uid(rng):
    return f"{rng.getrandbits(48):012x}"


def readout(q, inertia):
    energy = q**2 / (2 * inertia)
    return list(map(str, (q, energy, -7 * SCALE * energy / 4, -9 * SCALE * energy / 8,
                          2 * SCALE * energy - 4 * SCALE * q, 2 * SCALE * energy + 4 * SCALE * q)))


def reference(geometry, inertia, spring, twist, records):
    z_s, z = map(F, geometry)
    weights = [z_s, z, z]
    total, difference = F(0), F(0)
    pending_e = sum(F(p * p) / (2 * w) for _, packet in records for p, w in zip(packet, weights, strict=True))
    pending_p = sum(sum(packet) for _, packet in records)
    baseline_e, baseline_p = pending_e + spring * twist**2 / 2, pending_p
    delivered_e, delivered_p = F(0), F(0)
    observations = {}
    for mark, incident in records:
        source, left, right = incident
        yoke = (total + source + left + right) / (2*inertia + z_s + 2*z)
        slip = 2*(difference + left - right - spring*twist) / (2*inertia + 2*z + spring)
        result = [2*z_s*yoke - source, 2*z*yoke + z*slip - left, 2*z*yoke - z*slip - right]
        total, difference = 4*inertia*yoke - total, 2*inertia*slip - difference
        twist += slip
        pending_e -= sum(F(p*p)/(2*w) for p,w in zip(incident, weights, strict=True))
        pending_p -= sum(incident)
        delivered_e += sum(p**2/(2*w) for p,w in zip(result, weights, strict=True))
        delivered_p += sum(result)
        observations[mark] = {
            "stores": [str((total+difference)/2), str((total-difference)/2), str(twist)],
            "budget": [str(pending_p+delivered_p+total),
                       str(pending_e+delivered_e+(total**2+difference**2)/(4*inertia)+spring*twist**2/2)],
            "outgoing": {port: readout(q,w) for port,q,w in zip(PORTS,result,weights,strict=True)},
        }
    return {"observations": observations, "initial_budget": list(map(str, (baseline_p, baseline_e)))}


def case(rng, geometry, inertia, spring, twist, drive):
    case_id, rows, ordered = uid(rng), [], []
    parent = None
    angle = F(rng.randint(1, 5), rng.randint(2, 7))
    for incident in drive:
        mark = uid(rng)
        rows.append([mark, parent, incident])
        ordered.append((mark, incident))
        parent = mark
    rng.shuffle(rows)
    packet = {
        "id": case_id, "port_inertias": list(geometry), "hub_inertia": inertia,
        "coupon": {"torque": str(spring*angle), "angle": str(angle)},
        "initial_twist": str(twist), "records": rows,
    }
    return packet, reference(geometry, inertia, spring, twist, ordered)


def issue(public, vault):
    rng = random.Random(SEED)
    packets, targets, stiffness, nulls, prestress, zeros = [], {}, [], [], [], []

    def add(geometry, inertia, k, twist, drive):
        packet, target = case(rng, geometry, inertia, k, twist, drive)
        packets.append(packet)
        targets[packet["id"]] = target
        return packet["id"]

    for index in range(24):
        inertia = rng.randint(1, 3)
        z = 6*inertia + rng.randint(3, 8)
        geometry = (rng.randint(3, 13), z)
        r = F(1, rng.randint(3, 6))
        plus = 4*z/(1+r) - 2*inertia - 2*z
        minus = 4*z/(1-r) - 2*inertia - 2*z
        kick = rng.choice([-1, 1])*rng.randint(4, 17)
        tail = [[rng.randint(-8, 8) for _ in PORTS] for _ in range(4)]
        drive = [[0, kick, -kick], [0, 0, 0], *tail, *([[0, 0, 0]]*4)]
        stiffness.append([add(geometry, inertia, plus, F(0), drive),
                          add(geometry, inertia, minus, F(0), drive)])
        if index < 8:
            critical = F(2*(z-inertia))
            nulls.append(add(geometry, inertia, critical, F(0), drive))
            twist = F(rng.randint(2, 7), rng.randint(3, 8))
            quiet = [[0, 0, 0]]*len(drive)
            prestress.append([add(geometry, inertia, plus, twist, quiet),
                              add(geometry, inertia, plus, -twist, quiet)])
            zeros.append(add(geometry, inertia, plus, F(0), quiet))
    rng.shuffle(packets)
    dump(public, {"fixture": FIXTURE, "cases": packets})
    dump(vault, {"targets": targets, "stiffness": stiffness, "nulls": nulls,
                 "prestress": prestress, "zeros": zeros})
    vault.chmod(0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    issue(args.public, args.vault)
