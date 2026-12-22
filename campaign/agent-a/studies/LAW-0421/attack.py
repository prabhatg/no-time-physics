"""Independent identifiability challenge. No fitted data or random samples."""
from itertools import product
from statistics import NormalDist
import numpy as np

def row(A, Z, F=1.0):
    asym = (A-2*Z)/A
    coul = Z*(Z-1)/A**(4/3)
    return np.array([1., F*(.093-.036/A**(1/3)-.020*asym**2-.00014*coul),
                    F*.0017*asym, F*.00055*Z/A,
                    F*1e-4*(-1.4+8.2*Z/A+7.7*coul)])

isotopes = [(9,4),(48,22),(195,78),(56,26),(28,14),(27,13)]
def design(Fs):
    be,ti,pt,fe,si,al = [row(A,Z,F) for (A,Z),F in zip(isotopes,Fs)]
    earth = (fe+2*si)/3
    dg = np.array([1.,0,0,0,0])
    return np.array([dg,earth,ti-pt,be-ti]), be-al

def witness(M):
    assert np.linalg.matrix_rank(M[:,:4]) == 4
    v = np.r_[np.linalg.solve(M[:,:4],-M[:,4]),1.]
    assert np.max(abs(M @ v)) < 1e-12
    return v

def out(label, *numbers):
    print(label, *('%.11g'%x for x in numbers))

M, new = design([1.]*6)
v = witness(M)
out("null_vector", *v)
out("ranks_before_after_Be_Al",np.linalg.matrix_rank(M),np.linalg.matrix_rank(np.vstack([M,new])))
assert np.linalg.matrix_rank(np.vstack([M,new])) == 5
g, h = 3e-6, 3e-6
trace = g*M[0]
rival = trace + h*v
assert np.max(abs(M @ rival - M @ trace))/g < 1e-12
out("calibration_dg_Earth_Ti-Pt_Be-Ti",g,g,0,0)
out("d_alpha_trace_rival",trace[-1],rival[-1])
out("dg_squared",g*g)
eta = (M[1]@rival)*(new@rival)
out("eta_Be-Al_Earth",eta)
assert abs(eta/(-4.23593781e-15)-1)<1e-8

def power(s):
    z = NormalDist().inv_cdf(.975)
    return NormalDist().cdf(-z-s) + NormalDist().cdf(s-z)
out("size_power_sigma1.3e-13_sigma1.5e-15",power(0.),power(eta/1.3e-13),power(eta/1.5e-15))

# Robustness only at enumerated points. Re-solving trades universality for tuning.
drift, changed = [], []
for factors in product([.999,1.001],repeat=6):
    N,extra = design(factors)
    w = witness(N)
    drift.append(abs((N[1]@rival)*(N[2]@rival)))
    changed.append((N[1]@(trace+h*w))*(extra@(trace+h*w)))
out("64_corners_fixed_rival_max_abs_eta_Ti-Pt",max(drift))
out("64_corners_retuned_eta_Be-Al_min_max",min(changed),max(changed))

# A different kernel if d_g is not separately known, even adding materials at F=1.
u = np.array([-.00055/2,0,.00055/2/.0017,1.,0])
for A,Z in isotopes:
    assert abs(row(A,Z)@u)<1e-16
out("neutral_kernel_free_dg",*u)
