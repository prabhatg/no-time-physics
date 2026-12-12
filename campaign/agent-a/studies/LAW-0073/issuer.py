"""Issue local histories and a separate displacement-coordinate reference."""

import argparse
import json
import random
from fractions import Fraction as F
from pathlib import Path

from linear import chain_laplacian, solve_vector

SEED = 731207
SCALE = F(1, 8192*16)
FIXTURE = {"scale": str(SCALE), "phase_gain": "7/4", "hazard_gain": "9/8"}
PORTS = ("center","left","right")
NODES = (4,0,8)


def dump(path,data):
    with path.open("x") as out:
        json.dump(data,out,sort_keys=True,separators=(",",":"),allow_nan=False)
        out.write("\n")


def uid(rng):
    return f"{rng.getrandbits(48):012x}"


def descriptor(masses, springs, laplacian):
    shape = [F(4-i,4) for i in range(9)]
    interior = [row[1:-1] for row in laplacian[1:-1]]
    dressed = [m*s for m,s in zip(masses[1:-1],shape[1:-1],strict=True)]
    displaced = solve_vector(interior,dressed)
    return {
        "series_stiffness": str(1/sum(1/k for k in springs)),
        "total_inertia": str(sum(masses)),
        "leading_odd_inertia": str(sum(m*s*s for m,s in zip(masses,shape,strict=True))),
        "second_odd_coefficient": str(-sum(a*b for a,b in zip(dressed,displaced,strict=True))),
    }


def meter(momentum, port_mass):
    energy = momentum**2/(2*port_mass)
    return list(map(str,(momentum,energy, -7*SCALE*energy/4, -9*SCALE*energy/8,
                         SCALE*(2*energy-4*momentum),SCALE*(2*energy+4*momentum))))


def reference(spec, records):
    masses = list(map(F,spec["inertias"]))
    springs = list(map(F,spec["springs"]))
    ports = list(map(F,spec["ports"]))
    lap = chain_laplacian(springs)
    left = [[a/2 for a in row] for row in lap]
    right = [[-a/2 for a in row] for row in lap]
    for i,m in enumerate(masses):
        left[i][i] += 2*m
        right[i][i] += 2*m
    for j,z in zip(NODES,ports,strict=True):
        left[j][j] += 2*z
        right[j][j] += 2*z
    theta = [F(0)]*9
    p = [F(0)]*9
    pending_J = sum(sum(drive) for _, drive in records)
    pending_E = sum(F(q*q)/(2*z) for _,drive in records for q,z in zip(drive,ports,strict=True))
    delivered_J = delivered_E = F(0)
    initial = list(map(str,(pending_J,pending_E)))
    result = {}
    for mark,drive in records:
        rhs = [2*u+sum(a*b for a,b in zip(row,theta,strict=True)) for u,row in zip(p,right,strict=True)]
        for j,q in zip(NODES,drive,strict=True):
            rhs[j] += 2*q
        next_theta = solve_vector(left,rhs)
        delta = [a-b for a,b in zip(next_theta,theta,strict=True)]
        p = [2*m*v-u for m,v,u in zip(masses,delta,p,strict=True)]
        q = [2*z*delta[j]-incoming for j,z,incoming in zip(NODES,ports,drive,strict=True)]
        theta = next_theta
        strain = [b-a for a,b in zip(theta[:-1],theta[1:],strict=True)]
        pending_J -= sum(drive)
        pending_E -= sum(p*p/(2*z) for p,z in zip(drive,ports,strict=True))
        delivered_J += sum(q)
        delivered_E += sum(value**2/(2*z) for value,z in zip(q,ports,strict=True))
        stored_E = sum(a*a/(2*m) for a,m in zip(p,masses,strict=True)) + sum(
            k*x*x/2 for k,x in zip(springs,strain,strict=True))
        result[mark] = {
            "state": [list(map(str,p)),list(map(str,strain))],
            "budget": list(map(str,(pending_J+delivered_J+sum(p),pending_E+delivered_E+stored_E))),
            "ports": {name: meter(out,z) for name,out,z in zip(PORTS,q,ports,strict=True)},
        }
    return {"observations": result, "initial_budget": initial, "descriptor": descriptor(masses,springs,lap)}


def issue(public, vault):
    rng = random.Random(SEED)
    cases, targets, pairs, mirrors, mixed, zeros = [], {}, [], [], [], []

    def add(masses, springs, ports, train):
        label, prev = uid(rng), None
        records, ordered = [], []
        for drive in train:
            mark = uid(rng)
            records.append([mark,prev,drive])
            ordered.append((mark,drive))
            prev = mark
        rng.shuffle(records)
        spec = {"id":label,"inertias":masses,"springs":springs,"ports":ports,"records":records}
        cases.append(spec)
        targets[label] = reference(spec,ordered)
        return label

    for i in range(24):
        m = rng.randint(30,46)
        b = rng.randint(5,12)
        s = rng.randint(1,3)
        a,c,d = [s*step for step in (3,-8,5)]
        plus = [b,m+a,m+c,m+d,m,m+d,m+c,m+a,b]
        minus = [b,m-a,m-c,m-d,m,m-d,m-c,m-a,b]
        springs = [rng.randint(4,12)]*8
        port = rng.randint(4,11)
        ports = [rng.randint(5,14),port,port]
        pulse = rng.choice([-1,1])*rng.randint(6,19)
        tail = [rng.randint(-8,8) for _ in range(4)]
        train = [[0,pulse,-pulse],*([[0,0,0]]*3),*[[0,q,-q] for q in tail],*([[0,0,0]]*4)]
        first = add(plus,springs,ports,train)
        pairs.append([first,add(minus,springs,ports,train)])
        if i < 8:
            mirrors.append([first,add(plus,springs,ports,[[-q for q in drive] for drive in train])])
            mixed.append(add(minus,springs,ports,[[rng.randint(-9,9) for _ in PORTS] for _ in train]))
            zeros.append(add(plus,springs,ports,[[0,0,0]]*len(train)))
    rng.shuffle(cases)
    dump(public,{"fixture":FIXTURE,"cases":cases})
    dump(vault,{"targets":targets,"pairs":pairs,"mirrors":mirrors,"mixed":mixed,"zeros":zeros})
    vault.chmod(0o600)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("public",type=Path)
    p.add_argument("vault",type=Path)
    args = p.parse_args()
    issue(args.public,args.vault)
