"""Post-score positive control with explicit local canonical wave modes."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from linear import identity, multiply, transpose


def walker(cells):
    dim = 3*cells
    scatter = [[F(0) for _ in range(dim)] for _ in range(dim)]
    for i in range(cells):
        for a in range(3):
            for b in range(3):
                scatter[3*i+a][3*i+b] = F(2,3)-int(a==b)
    # Directions use channel 0 right, 1 left, and 2 local memory.
    routing = []
    for i in range(cells):
        routing.extend([
            3*(i+1) if i+1<cells else 3*i+1,
            3*(i-1)+1 if i else 0,
            3*i+2,
        ])
    if len(set(routing)) != dim:
        raise ValueError("Routing ceased to be reversible")
    one_step = [[F(0) for _ in range(dim)] for _ in range(dim)]
    for source,dest in enumerate(routing):
        one_step[dest] = scatter[source]
    return one_step


def run(cells=9):
    transform = walker(cells)
    n = len(transform)
    ident = identity(n)
    commute = multiply(transform,transpose(transform)) == ident
    momentum = all(sum(col)==1 for col in transpose(transform))
    quadratic = multiply(transpose(transform),transform)==ident
    # Same real rotation on q and p preserves the canonical block iff O O^T=I.
    q = [F(0)]*n
    p = [F(0)]*n
    q[2],p[2]=F(1,2),F(1)
    first_far = None
    strictly_local = True
    record = []
    for rank in range(cells+2):
        nonzero = [i//3 for i,(a,b) in enumerate(zip(q,p,strict=True)) if a or b]
        strictly_local &= max(nonzero) <= rank
        if first_far is None and cells-1 in nonzero:
            first_far = rank
        record.append({"rank":rank,"furthest":max(nonzero),"far_p":[str(v) for v in p[-3:]],
                       "energy":str(sum(x*x for x in q+p)/2),"sum_p":str(sum(p))})
        q,p = [[sum(a*b for a,b in zip(row,field,strict=True) if a and b)
                for row in transform] for field in (q,p)]
    return {
        "summary":{"sites":cells,"excitation_energy_exact":quadratic,"canonical_exact":commute,
                   "sum_momentum_exact":momentum,"graph_cone_exact":strictly_local,
                   "first_far_rank":first_far,
                   "verified":quadratic and commute and momentum and strictly_local and first_far==cells-1},
        "trajectory":record,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("record",type=Path)
    args = parser.parse_args()
    result=run()
    with args.record.open("x") as out:
        json.dump(result,out,sort_keys=True,indent=2)
        out.write("\n")
    print(json.dumps(result["summary"],sort_keys=True,indent=2))
