"""Independent infinite-window calculation by analytic integration of spectral modes."""
import argparse
import csv
import os
from fractions import Fraction
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import eig, solve

PRIME = 2_147_483_647
KAPPAS = (0.25, 0.5, 1.0)


def spatial_edges(upper, lower, weights):
    """Use arm sites 0 through 5, launch 6, port 7, receiver sites 8 through 39."""
    a, b, c = weights[:3]
    if len(weights) != 3:
        raise ValueError("This apparatus takes three spatial couplings.")
    bonds = []
    for sites, coeffs in [([6, 0, 1, 2, 7], [a, 1, 1, c]),
                          ([6, 3, 4, 5, 7], [b, 1, 1, 1])]:
        bonds.extend((p, q, -v) for p, q, v in zip(sites, sites[1:], coeffs))
    labels = upper + lower
    assert len(upper) == len(lower) == 3 and set(labels) <= set(".AB")
    return bonds, labels


def entries(upper, lower, weights, length):
    bonds, labels = spatial_edges(upper, lower, weights)
    size = 8 + length
    bonds += [(j-1, j, -1) for j in range(8, size)]
    edges = [(x+i*size, y+i*size, v) for x,y,v in bonds for i in range(3)]
    for x, label in enumerate(labels):
        if label == "A":
            edges.append((x,x+size,Fraction(2,3)))
        if label == "B":
            edges.append((x,x+2*size,1))
    return size, edges


def mod_fraction(value):
    val = Fraction(value)
    return val.numerator * pow(val.denominator%PRIME, -1, PRIME) % PRIME


def dark_rank(upper,lower,weights):
    """Exact full-rank witness for absence of dark eigenstates via graph-only port Krylov space."""
    size, edges = entries(upper, lower, weights, 0)
    n = 3*size
    graph = [[0]*n for _ in range(n)]
    for x,y,v in edges:
        graph[x][y] = graph[y][x] = mod_fraction(v)
    pivots = {}
    vectors = [[int(i == 7+size*j) for i in range(n)] for j in range(3)]
    for power in range(n):
        for vector in vectors:
            v = vector.copy()
            for j in range(n):
                if v[j] and j in pivots:
                    coeff, basis = v[j], pivots[j]
                    v[j:] = [(a-coeff*b)%PRIME for a,b in zip(v[j:], basis[j:])]
                elif v[j]:
                    norm = pow(v[j],-1,PRIME)
                    pivots[j] = [a*norm%PRIME for a in v]
                    break
        if len(pivots)==n:
            return n, power
        vectors = [[sum(a*b for a,b in zip(row,v))%PRIME for row in graph] for v in vectors]
    return len(pivots), n-1


def integral(upper, lower, weights, kappa):
    """Return near/far internal click matrices after *infinite* no-click propagation."""
    size, edges = entries(upper, lower, weights, 32)
    n = 3*size
    generator = np.zeros((n,n),complex)
    for x,y,v in edges:
        generator[x,y] = generator[y,x] = -1j*float(v)
    for i in range(3):
        for j in range(8,size):
            generator[i*size+j,i*size+j] = -kappa/2
    launch = np.zeros(n)
    launch[6] = 1.
    poles, modes = eig(generator)
    cond = np.linalg.cond(modes)
    if not np.isfinite(cond) or cond>1e8:
        raise RuntimeError(f"Poorly conditioned modal basis: {cond}")
    starts = solve(modes,launch)
    # Full Krylov rank will be required by audit(); imaginary-axis poles are
    # ruled out exactly at the selected rational lock, in addition to this guard.
    if max(poles.real)>=0:
        raise RuntimeError("Nondecaying mode encountered; rank-deficient locks require dark projection.")
    modes *= starts
    weights_int = -1/(poles[:,None]+poles[None,:].conj())
    integrated = (modes@weights_int) @ modes.conj().T
    forcing = np.outer(launch,launch)
    residual = np.linalg.norm(generator@integrated+integrated@generator.conj().T+forcing,ord='fro')
    def subblock(cells):
        return kappa*sum(integrated[np.ix_([x+i*size for i in range(3)],
                                             [x+i*size for i in range(3)])] for x in cells)
    return (subblock(range(8,10)), subblock(range(10,size))), cond, -max(poles.real), residual


def audit(routes, rates):
    rows, matrices = [], []
    with routes.open() as stream:
        for route in csv.DictReader(stream):
            key, upper, lower = (route[k] for k in ("route","upper","lower"))
            weights = [Fraction(route[k]) for k in "abc"]
            rank, power = dark_rank(upper, lower, weights)
            if rank != 24:
                raise RuntimeError(f"Port-invisible subspace not excluded by modular rank {rank}")
            for k in rates:
                (near,far), cond, decay, residual = integral(upper,lower,weights,k)
                near_mass,far_mass = np.trace(near).real,np.trace(far).real
                for label,matrix in (("near",near),("far",far)):
                    for i,probe1 in enumerate("SAB"):
                        for j,probe2 in enumerate("SAB"):
                            matrices.append(dict(route=key,kappa=k,region=label,row=probe1,col=probe2,
                                                 real=matrix[i,j].real,imag=matrix[i,j].imag))
                rho = far/far_mass
                rows.append(dict(route=key,kappa=k,krylov_rank=rank,highest_power=power,
                                 min_decay=decay,eigenvector_condition=cond,balance_residual=residual,
                                 near=near_mass,far=far_mass,dark=0.,
                                 mass_closure_error=abs(near_mass+far_mass-1),
                                 p_A=rho[1,1].real,p_B=rho[2,2].real,
                                 X_A=2*rho[1,0].real,Q_A=-2*rho[1,0].imag,
                                 X_B=2*rho[2,0].real,Q_B=-2*rho[2,0].imag))
                assert max(abs(near_mass+far_mass-1), residual) < 1e-8
    return rows,matrices


def save(path, rows):
    with path.open('w',newline='') as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v,'.16g') if isinstance(v,(float,np.floating)) else v
                             for k,v in row.items()})


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--routes',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--rates',type=float,nargs='+',default=KAPPAS)
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows, matrices = audit(args.routes,args.rates)
    save(args.out/'modal_summary.csv',rows)
    save(args.out/'modal_matrices.csv',matrices)


if __name__=='__main__':
    main()
