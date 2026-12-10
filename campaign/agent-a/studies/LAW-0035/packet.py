"""LAW-0035. Local link work, response space and ordered packet tests."""
import csv
import json
from pathlib import Path
from math import cos, pi, sin

import numpy as np

OUT = Path(__file__).resolve().parent
P = 17
J = .25
TOL = 1e-10
ANGLE = 2*pi/P
EPS = .001
FIRST = [(16, x) for x in range(8)]
ADJACENT = FIRST + [(15, x) for x in range(7)]
VACUUM = [(n, 0) for n in range(2, 17)]


def constraint(total, x):
    row = np.zeros(17, dtype=int)
    for i in (x+1, total-x-1):
        row[i] += 1
    for i in (x, total-x):
        row[i] -= 1
    return row


def eliminate(links):
    """Solve for f(2)..f(16) modulo 17 after fixing the zero and unit values."""
    raw = np.array([constraint(*p) for p in links])
    system = np.column_stack((raw[:,2:], -raw[:,1])) % P
    rank = 0
    for j in range(15):
        pivots = np.flatnonzero(system[rank:,j])
        if not len(pivots):
            continue
        index = rank + pivots[0]
        system[[rank,index]] = system[[index,rank]]
        system[rank] = system[rank] * pow(int(system[rank,j]), -1, P) % P
        for i in range(len(system)):
            if i != rank:
                system[i] = (system[i] - system[i,j]*system[rank]) % P
        rank += 1
    assert not np.any(system[rank:,-1])
    answer = system[:,-1].tolist() if rank == 15 else None
    return dict(rank=rank, choices=P**(15-rank), answer=answer)


def local_measurement(n, x, phases):
    """Launch the lower eigenstate and read the two output ports independently."""
    bare = n*np.eye(2)
    h = bare + J*np.array([[0,1],[1,0]])
    state = np.array([1.,-1.])/np.sqrt(2)
    other = np.array([1.,1.])/np.sqrt(2)
    branch_phases = [phases[x]+phases[n-x], phases[x+1]+phases[n-x-1]]
    gate = np.diag(np.exp(1j*np.array(branch_phases)))
    out = gate @ state
    work = (np.vdot(out,h@out) - np.vdot(state,h@state)).real
    dark = abs(np.vdot(other,out))**2
    quadrature = -2*(out[0].conj()*out[1]).imag
    operator_error = np.max(abs(gate.conj().T@h@gate-h))
    assert np.max(abs(gate.conj().T@bare@gate-bare)) < TOL
    residual = constraint(n,x) @ phases
    assert abs(dark-(1-cos(residual))/2) < TOL
    assert abs(work-2*J*dark) < TOL
    assert abs(quadrature-sin(residual)) < TOL
    assert (operator_error < TOL) == (abs(np.exp(1j*residual)-1) < TOL)
    return [float(dark),float(work),float(quadrature),float(operator_error)]


def precision(links, expected):
    # In lifted radians the link residual is a difference of increment errors.
    graph = {i:[] for i in range(1,17)}
    for n,x in links:
        i,j = x+1,n-x
        graph[i].append(j)
        graph[j].append(i)
    distance = {1:0}
    queue = [1]
    for node in queue:
        for other in graph[node]:
            if other not in distance:
                distance[other] = distance[node]+1
                queue.append(other)
    increments = [distance[i] for i in range(1,17)]
    witness = ANGLE*np.arange(17)+EPS*np.cumsum([0]+increments)
    residuals = [constraint(n,x)@witness for n,x in links]
    assert max(map(abs,residuals)) <= EPS+TOL
    matrix = np.array([constraint(n,x)[2:] for n,x in links])
    coefficients = np.linalg.inv(matrix)[-1]
    assert abs(sum(abs(coefficients))-sum(increments)) < TOL
    hit = abs(witness[16]-16*ANGLE-expected*EPS) < TOL
    return dict(distances=increments, multiplier=sum(increments), forecast=expected, forecast_pass=bool(hit),
                max_error_rad=round(float(witness[16]-16*ANGLE),10),
                allowed_link_rad_for_001=.01/sum(increments))


def compositions(total):
    for mask in range(1 << (total-1)):
        previous = 0
        parts = []
        for boundary in range(1,total):
            if mask & (1 << (boundary-1)):
                parts.append(boundary-previous)
                previous = boundary
        yield mask, parts+[total-previous]


def partitions(tables, totals, filename):
    counts = {}
    with (OUT/filename).open("w",newline="") as stream:
        write = csv.writer(stream).writerow
        write(["total","cut_mask",*tables.keys()])
        for total in totals:
            failures = {key:0 for key in tables}
            for mask, parts in compositions(total):
                residues = []
                for name, table in tables.items():
                    value = sum(int(table[n]) for n in parts) % P
                    residues.append(value)
                    mismatches = [(q*value-q*int(table[total])) % P != 0 for q in (1,2,3)]
                    assert len(set(mismatches))==1
                    failures[name] += int(mismatches[0])
                write([total,mask,*residues])
            counts[total] = failures
    return counts


def main():
    linear = np.arange(17)
    skew = linear.copy()
    skew[2],skew[14] = 6,10
    tables = dict(linear=linear, square=linear**2, reflected=skew,
                  winding=linear+P*(linear//2))
    report = {"sixteen":eliminate(FIRST)}
    assert report["sixteen"]["choices"] == P**7
    for name, links, expected in [("adjacent",ADJACENT,120),("vacuum",VACUUM,15)]:
        solution = eliminate(links)
        assert solution["answer"] == list(range(2,17))
        omissions = [eliminate(links[:i]+links[i+1:])["choices"] for i in range(len(links))]
        assert omissions == [17]*15
        report[name] = dict(solution=solution, omissions=omissions, precision=precision(links,expected))
    report["violations"] = {}
    with (OUT/"links.csv").open("w",newline="") as f:
        write=csv.writer(f).writerow
        write(["rule","total","x","signed_units","dark","work","quadrature","operator_error"])
        for name, table in tables.items():
            broken = []
            for n,x in sorted(set(ADJACENT+VACUUM)):
                measured = local_measurement(n,x,ANGLE*table)
                units = int((constraint(n,x)@table+8)%P-8)
                write([name,n,x,units,*measured])
                if measured[-1] >= TOL:
                    broken.append((n,x))
                if name == "reflected" and (n,x)==(15,1):
                    assert units == 8
                    report["reflected_test"] = measured
            report["violations"][name] = [len(set(broken)&set(s)) for s in (FIRST,ADJACENT,VACUUM)]
    assert report["violations"]["reflected"][0] == 0
    for rule in ("linear","winding"):
        assert report["violations"][rule] == [0,0,0]
    report["failures"] = partitions(tables, range(1,16), "totals-1-15.csv")
    report["failures"].update(partitions(tables, [16], "total-16.csv"))
    report["mismatches"] = {name:sum(c[name] for c in report["failures"].values()) for name in tables}
    assert report["mismatches"]["linear"] == report["mismatches"]["winding"] == 0
    routes = [[4],[2,2],[1,1,1,1]]
    report["three_clocks"] = {k:[int(q*sum(t[i] for i in path)%P)
                                   for q,path in enumerate(routes,1)] for k,t in tables.items()}
    assert list(report["three_clocks"].values()) == [[4,8,12],[16,16,12],[4,7,12],[4,8,12]]
    (OUT/"result.json").write_text(json.dumps(report,indent=2)+"\n")
    print(report["mismatches"],report["violations"],report["reflected_test"])


if __name__ == "__main__":
    main()
