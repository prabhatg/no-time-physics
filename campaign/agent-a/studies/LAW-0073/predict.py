"""Direct strain and angular-momentum prediction on the issued event chain."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

PORTS = ("center","left","right")
NODES = (4,0,8)


def follow(records):
    by_parent = {row[1]: row for row in records}
    if len(by_parent) != len(records) or len({row[0] for row in records}) != len(records):
        raise ValueError("Ambiguous event chain")
    parent = None
    for _ in records:
        mark, _, input_packet = by_parent[parent]
        yield mark,input_packet
        parent = mark
    if parent in by_parent:
        raise ValueError("Invalid terminal event")


def triangular(diagonal, between, rhs):
    """Solve the symmetric tridiagonal local balance by elimination."""
    d = diagonal.copy()
    values = rhs.copy()
    for i,w in enumerate(between):
        ratio = w/d[i]
        d[i+1] -= ratio*w
        values[i+1] -= ratio*values[i]
    x = [F(0)]*len(d)
    x[-1] = values[-1]/d[-1]
    for i in range(len(between)-1,-1,-1):
        x[i] = (values[i]-between[i]*x[i+1])/d[i]
    return x


def kinetic(momenta, inertias):
    return sum(p*p/(2*m) for p,m in zip(momenta,inertias,strict=True))


def meter(momentum, inertia, scale, phase_gain, hazard_gain):
    e = momentum*momentum/(2*inertia)
    progress = -scale*e
    common = 2*scale*e
    signed = -4*scale*momentum
    return list(map(str,(momentum,e,progress*phase_gain,progress*hazard_gain,
                         common+signed,common-signed)))


def predict_case(spec, fixture):
    masses = list(map(F,spec["inertias"]))
    springs = list(map(F,spec["springs"]))
    ports = list(map(F,spec["ports"]))
    gains = [F(fixture[n]) for n in ("scale","phase_gain","hazard_gain")]
    d = [2*m for m in masses]
    between = [-k/2 for k in springs]
    for i,k in enumerate(springs):
        d[i] += k/2
        d[i+1] += k/2
    for i,z in zip(NODES,ports,strict=True):
        d[i] += 2*z
    records = list(follow(spec["records"]))
    pending_J = sum(sum(incident) for _,incident in records)
    pending_E = sum(kinetic(incident,ports) for _,incident in records)
    initial = list(map(str,(pending_J,pending_E)))
    p = [F(0)]*9
    x = [F(0)]*8
    delivered_J = delivered_E = F(0)
    observations = {}
    for mark,drive in records:
        rhs = [2*v for v in p]
        for i,(k,extension) in enumerate(zip(springs,x,strict=True)):
            rhs[i] += k*extension
            rhs[i+1] -= k*extension
        for j,incident in zip(NODES,drive,strict=True):
            rhs[j] += 2*incident
        v = triangular(d,between,rhs)
        p = [2*m*w-old for m,w,old in zip(masses,v,p,strict=True)]
        x = [old+b-a for old,a,b in zip(x,v[:-1],v[1:],strict=True)]
        out = [2*z*v[j]-incident for j,z,incident in zip(NODES,ports,drive,strict=True)]
        pending_J -= sum(drive)
        pending_E -= kinetic(drive,ports)
        delivered_J += sum(out)
        delivered_E += kinetic(out,ports)
        stored_E = kinetic(p,masses)+sum(k*b*b/2 for k,b in zip(springs,x,strict=True))
        observations[mark] = {
            "state": [list(map(str,p)),list(map(str,x))],
            "budget": list(map(str,(pending_J+delivered_J+sum(p),pending_E+delivered_E+stored_E))),
            "ports": {port: meter(o,z,*gains) for port,o,z in zip(PORTS,out,ports,strict=True)},
        }
    return {"order":[mark for mark,_ in records],"initial_budget":initial,"observations":observations}


def predict(packet):
    calls, invariant = {}, 0
    for spec in packet["cases"]:
        result = predict_case(spec,packet["fixture"])
        reverse = {**spec,"records":spec["records"][::-1]}
        invariant += result == predict_case(reverse,packet["fixture"])
        calls[spec["id"]] = result
    return {"cases":calls,"presentation_matches":invariant}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public",type=Path)
    parser.add_argument("predictions",type=Path)
    args = parser.parse_args()
    result = predict(json.loads(args.public.read_text()))
    with args.predictions.open("x") as out:
        json.dump(result,out,sort_keys=True,separators=(",",":"),allow_nan=False)
        out.write("\n")
