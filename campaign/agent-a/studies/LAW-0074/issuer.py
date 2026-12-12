"""Issue opaque chains and independently certify their physical boundary response."""

import argparse
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path

H = F(1,2)
SEED = 741207
TERMS = 64
DECIMAL_GRID = 10**90
REFINEMENTS = (1,2,4,8)


def dump(path, value):
    with path.open("x") as out:
        json.dump(value,out,sort_keys=True,separators=(",",":"),allow_nan=False)
        out.write("\n")


def uid(rng):
    return f"{rng.getrandbits(48):012x}"


def bounds(center, radius):
    low,high = (center-radius)*DECIMAL_GRID,(center+radius)*DECIMAL_GRID
    floor = low.numerator//low.denominator
    ceil = -((-high.numerator)//high.denominator)
    return [str(F(floor,DECIMAL_GRID)),str(F(ceil,DECIMAL_GRID))]


def coefficients(t, parity):
    return [(-1)**j*t**(2*j+parity)/math.factorial(2*j+parity) for j in range(TERMS+1)]


def tail(rho, time, parity):
    exponent = 2*(TERMS+1)+parity
    ratio = rho*time*time/((exponent+1)*(exponent+2))
    if ratio>=1:
        raise ValueError("Geometric tail bound is unavailable")
    return rho**(TERMS+1)*time**exponent/math.factorial(exponent)/(1-ratio)


def solve(matrix, rhs):
    rows = [[*map(F,row),F(value)] for row,value in zip(matrix,rhs,strict=True)]
    for c in range(len(rows)):
        pivot = next(i for i in range(c,len(rows)) if rows[i][c])
        rows[c],rows[pivot] = rows[pivot],rows[c]
        rows[c] = [x/rows[c][c] for x in rows[c]]
        for j,row in enumerate(rows):
            if c!=j and row[c]:
                factor = row[c]
                rows[j] = [a-factor*b for a,b in zip(row,rows[c],strict=True)]
    return [row[-1] for row in rows]


def chain_reference(masses, springs, driven, probes):
    n=len(masses)
    k=[[F(0)]*n for _ in masses]
    for i,rate in enumerate(springs):
        k[i][i]+=rate
        k[i+1][i+1]+=rate
        k[i][i+1]-=rate
        k[i+1][i]-=rate
    op=[[a/m for a,m in zip(row,masses,strict=True)] for row in k]
    rho=max(sum(map(abs,row)) for row in op)
    impulse=[F(i==driven) for i in range(n)]
    powers=[impulse]
    for _ in range(TERMS):
        previous=powers[-1]
        powers.append([sum(a*previous[j] for j,a in enumerate(row) if a) for row in op])
    observations={}
    for step in range(1,5):
        t=H*step
        p,q=coefficients(t,0),coefficients(t,1)
        err_p,err_q=tail(rho,t,0),tail(rho,t,1)
        observations[str(step)] = {
            label: {
                "p":bounds(sum(w*seq[i] for w,seq in zip(p,powers,strict=True)),err_p),
                "q":bounds(sum(w*seq[i] for w,seq in zip(q,powers,strict=True))/masses[i],err_q/masses[i]),
            } for label,i in probes.items()
        }
    a=[[H*H*k[i][j]/2+(2*masses[i] if i==j else 0) for j in range(n)] for i in range(n)]
    midpoint_velocity=solve(a,[2*x for x in impulse])
    far=probes["remote"]
    return {
        "observations":observations,
        "static_compliance":str(sum(F(1,k) for k in springs)),
        "midpoint_far_first":str(2*masses[far]*midpoint_velocity[far]),
        "prefactor_far_first":str(powers[n-1][far]*(-1)**(n-1)/math.factorial(2*(n-1))),
        "spectral_bound":str(rho),
    }


def issue(public, vault):
    rng=random.Random(SEED)
    fixtures, exact, modes, spectrum=[],{},[],{}
    for trial in range(16):
        n=11+trial%8
        masses=[rng.randint(3,9) for _ in range(n)]
        springs=[rng.randint(2,8) for _ in range(n-1)]
        impulse=rng.choice((0,n-1))
        remote=n-1-impulse
        label=uid(rng)
        probes={"drive":impulse,"center":n//2,"remote":remote}
        node_rows=[[i,m] for i,m in enumerate(masses)]
        link_rows=[[i,i+1,k] for i,k in enumerate(springs)]
        rng.shuffle(node_rows)
        rng.shuffle(link_rows)
        fixtures.append({"id":label,"nodes":node_rows,"links":link_rows,"impulse":impulse,"probes":probes})
        exact[label]=chain_reference(masses,springs,impulse,probes)
    bulk = [(mu,x) for mu in map(F,("1/4","1/2","1","2","3")) for x in (1,0,-1,-2)]
    for mu,x in bulk:
        label=uid(rng)
        lam=mu*(2-x)
        target=sum(c*lam**j for j,c in enumerate(coefficients(H,0)))
        modes.append({"id":label,"spring_per_inertia":str(mu),"twice_cos_k":x})
        spectrum[label]={"physical":bounds(target,tail(lam,H,0)),
                         "midpoint":str((1-H*H*lam/4)/(1+H*H*lam/4))}
    rng.shuffle(fixtures)
    rng.shuffle(modes)
    dump(public,{"pitch":str(H),"refinements":REFINEMENTS,"fixtures":fixtures,"modes":modes})
    dump(vault,{"boundaries":exact,"spectrum":spectrum})
    vault.chmod(0o600)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("public",type=Path)
    parser.add_argument("vault",type=Path)
    args=parser.parse_args()
    issue(args.public,args.vault)
