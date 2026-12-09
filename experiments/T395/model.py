"""One SU(2) vertex with four outgoing j=1/2 legs. Planar geometry is unnecessary."""
import math
import numpy as np

AREA = 1.1
CAL = 1 - 0.75 * math.sin(AREA / 2) ** 2
ACTIONS = {
    "T395": ("Pair-singlet return after two coherent exchanges", "Split a single crossed-pair pulse into two contacts. The rival inserts an unread pair meter between contacts."),
    "G458": ("Reading the third pairing after crossed exchanges", "Read pair 13 following rotations on 12 and 23. The rival reorders all contacts in reverse."),
    "T396": ("A signed chirality analyzer reads exchange order", "Project the normalized commutator of two pair channels onto its positive branch. The rival reverses contact order."),
    "G459": ("Backaction of an unread intermediate singlet meter", "After a partial rotation, measure pair 12 without retaining its binary label and test recovery. The rival treats the unread operation as idle."),
    "T397": ("Repeated singlet-clock cells with a noncommuting internal kick", "Count final returns to the initial pairing across 0–5 cells. The rival accumulates each type of contact into one homogeneous exposure.")
}


def fixtures(eid):
    # Calibration and zero are independent of all settings in the held-out scan.
    return [dict(k=k, x=x) for k, x in [(0, 0), (1, .42), (2, .76), (3, 1.19), (4, 1.62), (5, 2.1), (6, -1.33), (7, 2.66)]]


def sequence(eid, row):
    k, x = row["k"], row["x"]
    if eid == "T395":
        return [("B", x * .38), ("B", x * .62)], "A"
    if eid == "G458":
        return [("B", x), ("A", .9*x)], "C"
    if eid == "T396":
        return [("B", x), ("A", 1.21*x)], "Y"
    if eid == "G459":
        return [("B", x), ("unread", 0), ("B", -x)], "A"
    return [("B", .71), ("A", x*.54)] * (k % 6), "A"


def change(eid, ops):
    if eid == "T395":
        return [ops[0], ("unread_B", 0), ops[1]] if any(w for _,w in ops) else ops
    if eid in ("G458", "T396"):
        return list(reversed(ops))
    if eid == "G459":
        return [op for op in ops if op[0] != "unread"]
    return [(tag, sum(w for t,w in ops if t == tag)) for tag in ["B", "A"]]


def reduced(eid, row, rival=False):
    # Analytical SU(2) recoupling on the two singlet multiplicities.
    v = np.array([1., 0.])
    b = np.array([.5, math.sqrt(3)/2])
    c = np.array([.5, -math.sqrt(3)/2])
    ps = {key: np.outer(a,a) for key,a in [("A",v),("B",b),("C",c)]}
    ident = np.eye(2)
    ps["Y"] = (ident + 4j/math.sqrt(3)*(ps["A"]@ps["B"]-ps["B"]@ps["A"]))/2
    state = ps["A"].astype(complex)
    g = 2*math.asin(math.sqrt((1-CAL)/.75))
    ops, sensor = sequence(eid, row)
    for tag, width in change(eid, ops) if rival else ops:
        if tag.startswith("unread"):
            p = ps["B" if tag == "unread_B" else "A"]
            state = p@state@p + (ident-p)@state@(ident-p)
        else:
            u = ident + np.expm1(-1j*g*width)*ps[tag]
            state = u@state@u.conj().T
    return float(np.trace(ps[sensor]@state).real)


def reference(eid, row):
    # Tensor-product benchmark: swap computational spin bits, construct bond
    # projectors, and diagonalize their full 16-dimensional generators.
    ident = np.eye(16)
    def bond(i, j):
        swap = np.zeros((16,16))
        for n in range(16):
            bits = list(format(n, "04b"))
            bits[i], bits[j] = bits[j], bits[i]
            swap[int("".join(bits),2), n] = 1
        return (ident-swap)/2
    a,b,c = bond(0,1),bond(1,2),bond(0,2)
    s = np.array([0, 1, -1, 0])/math.sqrt(2)
    psi = np.kron(s,s)
    ps = {"A":a,"B":b,"C":c,"Y":(ident+4j/math.sqrt(3)*(a@b-b@a))/2}
    state = np.outer(psi,psi)
    ops,sensor = sequence(eid,row)
    for op,width in ops:
        if op == "unread":
            state = a@state@a + (ident-a)@state@(ident-a)
        else:
            eig,vec = np.linalg.eigh(ps[op])
            u = (vec*np.exp(-1j*AREA*width*eig))@vec.T
            state = u@state@u.conj().T
    total_s2 = 3*ident + sum((.5*ident-2*bond(i,j) for i in range(4) for j in range(i+1,4)), np.zeros((16,16)))
    if abs(np.trace(state)-1) > 1e-10 or abs(np.trace(state@total_s2)) > 1e-10:
        raise ValueError("normalization or Gauss residual")
    return float(np.trace(state@ps[sensor]).real)


def calibration():
    return {"fixture":"one crossed-pair exchange of positive unit exposure, initially pair-12 singlet; count pair-12 returns", "datum":CAL,"branch":"0 < g < pi", "fit":"P12=1-(3/4)sin^2(g/2), gives g=1.1 rad per unit exposure","rival_fit":"No paired contacts, switching, or unread operation in calibration; every registered rival agrees."}

ASSUME = "Four j=1/2 legs meet at one vertex. SU(2) Gauss singlets, Hilbert tensor product, pair Hamiltonian proportional to its singlet projector, reciprocal exchange, exponential unitary gates, projective Born measurement, and ℏ=1 are supplied. The programmed signed pulse exposure is an external temporal unit and the order is externally controlled. Neither spatial length, light speed nor G enters. This tests a non-Abelian finite-vertex kinematic sector; it supplies neither continuum SU(3) QCD nor spatial gauge propagation."
ACCESS = "The pair apparatus receives the local pair labels and reports one singlet/non-singlet bit. The commutator analyzer, only used for T396, is a separately specified joint coherent analyzer on the entire vertex. Neither apparatus reads the wavefunction or a geometric length."


def records(eid,r,fineness=0):
    return [(reference(eid,r),1)]
