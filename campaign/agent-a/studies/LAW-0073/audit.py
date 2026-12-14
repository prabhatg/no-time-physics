"""Compare exact energy, Casimir, Poisson structure, and finite propagation."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from linear import add, diag, identity, multiply, solve, transpose


def structure(n):
    dim = 2*n-1
    poisson = [[F(0) for _ in range(dim)] for _ in range(dim)]
    for i in range(n-1):
        e = n+i
        poisson[i][e] = poisson[e][i+1] = F(1)
        poisson[e][i] = poisson[i+1][e] = F(-1)
    return poisson


def cayley(generator):
    ident = identity(len(generator))
    return solve(add(ident,generator,F(-1,2)),add(ident,generator,F(1,2)))


def gates(masses,springs):
    n = len(masses)
    dim = 2*n-1
    diagonal = [1/m for m in masses]+springs
    hamiltonian = diag(diagonal)
    bracket = structure(n)
    fields = multiply(bracket,hamiltonian)
    full = cayley(fields)
    split = identity(dim)
    for parity in (0,1):
        for i in range(parity,n-1,2):
            coord = (i,i+1,n+i)
            restricted = [[fields[a][b] for b in coord] for a in coord]
            next_gate = cayley(restricted)
            split_rows = multiply(next_gate,[split[index] for index in coord])
            for index,row in zip(coord,split_rows,strict=True):
                split[index] = row
    ident = identity(dim)
    kick = [[ident[i][j]+(F(1,2)*fields[i][j] if i<n else 0)
             for j in range(dim)] for i in range(dim)]
    drift = [[ident[i][j]+(fields[i][j] if i>=n else 0)
              for j in range(dim)] for i in range(dim)]
    canonical = multiply(kick,multiply(drift,kick))
    return hamiltonian,bracket,{"full_midpoint":full,"local_energy":split,"local_canonical":canonical}


def check(spec):
    masses,springs = [list(map(F,spec[name])) for name in ("inertias","springs")]
    n = len(masses)
    hamiltonian, bracket, updates = gates(masses,springs)
    summary = {}
    for name,s in updates.items():
        st = transpose(s)
        new_energy = multiply(st,multiply(hamiltonian,s))
        new_bracket = multiply(s,multiply(bracket,st))
        mismatches = [(i,j,new_bracket[i][j]-old)
                      for i,row in enumerate(bracket) for j,old in enumerate(row) if new_bracket[i][j]!=old]
        summary[name] = {
            "energy_exact": new_energy == hamiltonian,
            "angular_exact": all(sum(s[i][j] for i in range(n)) == int(j<n) for j in range(len(s))),
            "poisson_exact": not mismatches,
            "far_momentum_from_left": str(s[n-1][0]),
            "impulse_energy_change": str((new_energy[0][0]-hamiltonian[0][0])/2),
            "first_poisson_defect": [*mismatches[0][:2],str(mismatches[0][2])] if mismatches else None,
        }
    return summary


def audit(packet):
    selected = sorted(packet["cases"],key=lambda row:row["id"])[:8]
    result = {spec["id"]:check(spec) for spec in selected}
    polarity = {
        "full_midpoint": (True,True,True),
        "local_energy": (True,False,False),
        "local_canonical": (False,True,False),
    }
    verdicts = {mode: sum(
        values[mode]["angular_exact"] and
        (values[mode]["energy_exact"],values[mode]["poisson_exact"],F(values[mode]["far_momentum_from_left"])!=0)
        == expected and (mode != "local_canonical" or F(values[mode]["impulse_energy_change"]) != 0)
        for values in result.values()) for mode,expected in polarity.items()}
    return {"summary":{"fixtures":len(result),"verdict_matches":verdicts,
                       "registered_audit_pass":len(result)==8 and list(verdicts.values())==[8,8,8]},
            "cases":result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public",type=Path)
    parser.add_argument("audit",type=Path)
    args = parser.parse_args()
    report = audit(json.loads(args.public.read_text()))
    with args.audit.open("x") as out:
        json.dump(report,out,sort_keys=True,indent=2)
        out.write("\n")
    print(json.dumps(report["summary"],sort_keys=True,indent=2))
