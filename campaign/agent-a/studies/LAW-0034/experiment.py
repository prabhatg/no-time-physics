"""LAW-0034. The indices of the executor order records; they never drive a phase."""
import csv
import itertools
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
D = 17
EPS = 1e-11
ROOTS = np.exp(2j * np.pi * np.arange(D) / D)
# Occupations (A,B,L,R) in the two resonant manifolds AB,L,R and AL,AR,BB.
OCC = np.array([[1,1,0,0],[0,0,1,0],[0,0,0,1],[1,0,1,0],[1,0,0,1],[0,2,0,0]])
CASES = {"both": (True,True,True), "first": (True,True,False),
         "second": (True,False,True), "hop": (True,False,False), "bare": (False,False,False)}
PREDICTED = dict(both=17, first=289, second=289, hop=4913, bare=83521)


def energy(hopping, first, second):
    h = .25 if hopping else 0
    mat = np.diag([3.,3+h,3+h,4+h,4+h,4.])
    for i,j,coupling in [(1,2,-h), (3,4,-h), (0,1,first*.5/np.sqrt(2)),
                         (0,2,first*.5/np.sqrt(2)), (3,5,second/3/np.sqrt(2)),
                         (4,5,second/3/np.sqrt(2))]:
        mat[i,j] = mat[j,i] = coupling
    return mat


def enumerate_contacts():
    # A nonzero off-diagonal element of H tensored with the record identity
    # must connect the same pointer indices after the controlled permutation.
    candidates = np.array(list(itertools.product(range(D), repeat=4)), dtype=int)
    pointer = (candidates @ OCC.T) % D
    mask = np.zeros(len(candidates), dtype=int)
    summary = {}
    for bit, (name, active) in enumerate(CASES.items()):
        i, j = np.nonzero(np.triu(energy(*active), 1))
        ok = np.all(pointer[:,i] == pointer[:,j], axis=1)
        mask += ok.astype(int) << bit
        accepted = candidates[ok]
        summary[name] = [len(accepted), int(np.sum(accepted[:,0] == 1))]
        if name == "both":
            selected = accepted
    assert {k:v[0] for k,v in summary.items()} == PREDICTED
    assert np.array_equal(selected, np.arange(D)[:,None]*np.array([1,2,3,3]) % D)
    # Each column holds one R value. The header and report define the bit order.
    with (OUT / "enumeration.csv").open("w",newline="") as stream:
        write = csv.writer(stream).writerow
        write(["a","b","L",*[f"R{i}" for i in range(D)]])
        for triple, group in zip(itertools.product(range(D),repeat=3), mask.reshape(-1,D)):
            write([*triple,*group])
    np.savetxt(OUT / "solutions.csv", selected, delimiter=",", fmt="%d", header="a,b,l,r", comments="")
    return summary, selected[selected[:,0] == 1][0]


def fourier(k):
    return ROOTS[(-np.arange(D)*k) % D] / np.sqrt(D)


def joint_gate(gains):
    shift = (OCC @ gains) % D
    gate = np.zeros((6*D,6*D))
    for i, amount in enumerate(shift):
        rows = slice(i*D, (i+1)*D)
        gate[rows,rows] = np.roll(np.eye(D), amount, axis=0)
    return gate


def matrix_checks(selected):
    probes = {}
    for gains in [selected, [1,3,4,4], [2,5,6,7], [0,0,0,0], [9,1,10,10]]:
        gate = joint_gate(gains)
        assert np.allclose(gate.T @ gate, np.eye(6*D), atol=EPS, rtol=0)
        errors = {}
        for name, active in CASES.items():
            h = np.kron(energy(*active), np.eye(D))
            residual = gate.T @ h @ gate - h
            error = float(np.max(abs(residual)))
            shifts = (OCC @ gains) % D
            i,j = np.nonzero(energy(*active))
            assert (error < EPS) == bool(np.all(shifts[i] == shifts[j]))
            errors[name] = error
        probes[str(tuple(map(int,gains)))] = errors
    return probes


def work(gains):
    # Prepare the lower exchange eigenstate in the second sector.
    plus_c = np.array([0,0,0,1,1,0])/np.sqrt(2)
    bb = np.array([0,0,0,0,0,1])
    low = (plus_c - bb)/np.sqrt(2)
    high = (plus_c + bb)/np.sqrt(2)
    start = np.kron(low, fourier(4))
    end = joint_gate(gains) @ start
    dark = np.linalg.norm(high @ end.reshape(6,D))**2
    def change(active):
        h = np.kron(energy(*active), np.eye(D))
        return float(np.vdot(end, h @ end).real - np.vdot(start, h @ start).real)
    return dict(dark=float(dark), work=change(CASES["both"]), bare_work=change(CASES["bare"]))


def schedules(remaining):
    if not any(remaining):
        yield ""
    for j, n in enumerate(remaining):
        if n:
            rest = list(remaining)
            rest[j] -= 1
            for suffix in schedules(rest):
                yield "ABC"[j] + suffix


def read_path(gains, records, order):
    # Each device receives only its local record, via a conditional cyclic shift.
    a,b,l,r = gains
    response = {"A":[0,a], "B":[0,b,2*b], "C":[0,l,r]}
    initial = {"A":np.array([1,1])/np.sqrt(2), "B":np.array([1,np.sqrt(2),1])/2,
               "C":np.array([1/np.sqrt(2),.5,.5])}
    local = {key:vec.astype(complex) for key,vec in initial.items()}
    pending = {name:iter(seq) for name,seq in records.items()}
    for name in order:
        input_record = fourier(next(pending[name]))
        joint = np.array([x*np.roll(input_record, step)
                          for x,step in zip(local[name],response[name])])
        local[name] = joint @ input_record.conj()
        assert abs(np.linalg.norm(local[name])-1) < EPS
    factors = {name:x/initial[name] for name,x in local.items()}
    a1, b1, b2 = factors["A"][1], factors["B"][1], factors["B"][2]
    c1 = np.mean(factors["C"][1:])
    z = [a1,b1,c1]
    residues = [int(np.argmin(abs(ROOTS-value))) for value in z]
    assert max(abs(ROOTS[idx]-value) for idx,value in zip(residues,z)) < EPS
    return residues, [float(abs(a1*b1-c1)**2/4), float(abs(a1*c1-b2)**2/4)]


def transfer(selected):
    matched = dict(A=[2,2], B=[1,1,2], C=[4])
    routes = {"rest":dict(A=[1],B=[1],C=[1]), "matched":matched,
              "changed":dict(matched,C=[3]), "winding":dict(matched,A=[2,2]+[1]*17)}
    expected = dict(rest=[1,2,3],matched=[4,8,12],changed=[4,8,9],winding=[4,8,12])
    outputs = {}
    with (OUT / "paths.csv").open("w",newline="") as stream:
        write = csv.writer(stream).writerow
        write(["case","schedule","A","B","C","dark_1","dark_2"])
        for name, route in routes.items():
            runs = schedules([2,3,1]) if name=="matched" else ["".join(k*len(v) for k,v in route.items())]
            count = 0
            for order in runs:
                out, dark = read_path(selected,route,order)
                write([name,order,*out,*dark])
                assert out == expected[name]
                predicted = (1-np.cos(6*np.pi/D))/2 if name=="changed" else 0
                assert max(abs(p-predicted) for p in dark) < EPS
                count += 1
            outputs[name] = dict(local_records=route, schedules=count, residues=out, dark=dark)
    assert outputs["matched"]["schedules"] == 60
    return outputs


def nonlinear():
    # Explicit joint unitary, diagonal only in the Fourier basis of the register.
    def f(k,q):
        return (k*q + k*(k-1)*q*(q-1)) % D
    charges = OCC @ [1,2,3,3]
    gate = np.zeros((6*D,6*D), complex)
    for k in range(D):
        projector = np.outer(fourier(k),fourier(k).conj())
        gate += np.kron(np.diag(ROOTS[f(k,charges)]), projector)
    h = np.kron(energy(*CASES["both"]), np.eye(D))
    error = np.max(abs(gate.conj().T @ h @ gate - h))
    assert error < EPS and np.max(abs(gate.conj().T @ gate - np.eye(6*D))) < EPS
    rest = [f(1,q) for q in (1,2,3)]
    held = [f(4,q) for q in (1,2,3)]
    assert rest == [1,2,3] and held == [4,15,16] and f(4,2) != 2*f(4,1) % D
    return dict(rest=rest, held=held, joint_energy_error=float(error))


def observer():
    # Third factor is an observer that has not coupled to either branch.
    blank = np.array([1,0])
    joint = np.array([fourier(4),np.roll(fourier(4),1)])/np.sqrt(2)
    seen = np.outer(joint.ravel(),blank)
    assert np.max(abs(seen.conj().T @ seen - np.outer(blank,blank))) < EPS
    later_dark = np.linalg.norm(np.array([1,-1]) @ joint/np.sqrt(2))**2
    pointer = np.eye(D)[0]
    pointer_joint = np.array([pointer,np.roll(pointer,1)])/np.sqrt(2)
    visibility = 2*abs(np.vdot(*pointer_joint))
    assert visibility < EPS and abs(later_dark - (1-np.cos(8*np.pi/D))/2) < EPS
    return dict(blank_observer=[1,0], later_dark_given_idle=0, later_dark_given_contact=float(later_dark),
                pointer_visibility=float(visibility))


def main():
    counts, selected = enumerate_contacts()
    result = dict(counts_total_then_a1=counts, matrix_errors=matrix_checks(selected),
                  selected=work(selected), rival=work([1,3,4,4]), paths=transfer(selected),
                  observer=observer(), nonlinear=nonlinear())
    factor = 1-np.cos(8*np.pi/D)
    assert max(abs(x) for x in result["selected"].values()) < EPS
    assert abs(result["rival"]["dark"]-factor/2)<EPS and abs(result["rival"]["work"]-factor/3)<EPS
    assert abs(result["rival"]["bare_work"]) < EPS
    (OUT / "result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(counts, result["rival"], result["nonlinear"])


if __name__ == "__main__":
    main()
