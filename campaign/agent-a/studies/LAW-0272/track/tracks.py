"""Independent leading decay calculation plus transfer of pure-channel table."""
from math import sqrt, pi, exp
import numpy as np

m, v, rad = 1100., 246., .34318013205
N0, y0 = 9059.320649, .02549897756
GF, Vud, fpi, mpi = 1.1663787e-5, .974, .1302, .13957039
fN, mn, mh = .308, .939, 125.
hbarc = 1.973269804e-13  # GeV mm
table = np.loadtxt("widths.dat")
assert np.max(abs(table[:,2:].sum(axis=1)/table[:,1]-1)) < .0001
nodes, weights = np.polynomial.legendre.leggauss(64)
t = (nodes+1)/2


def lepton(d, mass):
    # E = mass + (d-mass)t^2 removes endpoint singularity
    E = mass+(d-mass)*t**2
    return GF**2/pi**3*np.dot(weights, (d-mass)*t*E*np.sqrt(E**2-mass**2)*(d-E)**2)


def leading(d):
    assert abs(lepton(d, 0)/(GF**2*d**5/(30*pi**3))-1) < 1e-12
    pion = (GF*Vud*fpi)**2*d**3/(2*pi)*sqrt(1-(mpi/d)**2)
    return np.array([lepton(d, .000511), lepton(d, .105658), pion])


def interp(d):
    assert table[0,0] <= d <= table[-1,0]
    return np.array([np.interp(d, table[:,0], col) for col in table.T[1:]])


def check_curve(d):
    # Compare linear with quadratic through the nearest three rows
    T = table[np.argsort(abs(table[:,0]-d))[:3]]
    a, b, c = T[:,0]
    p = sum(w*(d-j)*(d-k)/((i-j)*(i-k)) for w,i,j,k in
            zip(T[:,1], [a,b,c], [b,c,a], [c,a,b]))
    return abs(p/interp(d)[0]-1)


def run(label, N, norm, mode):
    y1, y2 = (norm, 0.) if mode == 0 else (norm/sqrt(2), mode*norm/sqrt(2))

    def eig(vev):
        u, w = y1*vev/sqrt(2), y2*vev/sqrt(2)
        lam, U = np.linalg.eigh([[0,m,u], [m,0,w], [u,w,N]])
        ind = np.argsort(abs(lam))
        return lam[ind], U[:,ind]

    lam, (a,b,n) = eig(v)
    s, M = np.sign(lam), abs(lam)
    wV, wA = (a+s*b)**2/2, (a-s*b)**2/2
    assert abs(sum(wV+wA)-2) < 1e-12 and max(wA[:2]) < 1e-11
    g = s[0]*sqrt(2)*n[0]*(y1*a[0]+y2*b[0])
    h = .01
    assert abs(g-(abs(eig(v+h)[0][0])-abs(eig(v-h)[0][0]))/(2*h)) < 1e-9
    if mode == -1:
        assert abs(g)<1e-15 and abs(M[0]-m)<1e-9
        g = 0.
    d = m+rad-M[:2]
    gap = M[1]-M[0]
    assert abs(gap-d[0]+d[1]) < 1e-10 and min(d)>mpi
    if mode == 1:
        assert abs(-v*g-2*gap*(N-m+gap)/(N-m+2*gap)) < 1e-10

    print(f"{label} N={N:.6f} norm={norm:.9f} gap_MeV={gap*1000:.6f}")
    rows = []
    for i,x in enumerate(d):
        lo = leading(x)*wV[i]
        row = interp(x)*wV[i]
        rows.append(row)
        assert max(abs(lo/row[1:4]-1)) < .07
        assert row[-1]/row[0] < .0002 and check_curve(x)<.0004
        print(f"  chi{i+1} MeV={x*1000:.6f} vector={wV[i]:.9f} leading_e_mu_pi_GeV",
              *[f"{r:.5e}" for r in lo], f"table_total_GeV={row[0]:.6e}")
    width = sum(rows)[0]
    ct = hbarc/width
    def displaced(dr):
        return hbarc/sum(wV[i]*interp(x+dr)[0] for i,x in enumerate(d))
    print(f"  BR1={rows[0][0]/width:.6f} ct_mm={ct:.5f} tau_ps={ct/0.299792458:.5f}",
          f"ct_rad_minus_plus_2MeV={displaced(-.002):.5f},{displaced(.002):.5f}")
    print("  survival_30_100mm_pT_over_mass_1", *[f"{exp(-r/ct):.4e}" for r in (30,100)])
    mu = mn*M[0]/(mn+M[0])
    amp = mu*g*fN*mn/(v*mh**2)*sqrt(.389379e-27/pi)
    xe = .9315*136
    vmin = 299792.458*sqrt(2*gap*(1/xe+1/M[0]))
    assert vmin > 900
    print(f"  Xe136_min_km_s={vmin:.2f} g_h={g:.6e} tree_SI_cm2={amp**2:.5e}",
          f"fN_low_high={(amp*.29/fN)**2:.5e},{(amp*.326/fN)**2:.5e}")
    print("  coherent_stress_cm2",*[f"{(amp+p)**2:.5e}" for p in (-1e-24,1e-24)])
    return gap, ct, amp, displaced


gap, ca, aa, _ = run("aligned", N0, y0, 1)
run("oneY", 10000., y0, 0)
g1, c1, a1, _ = run("matched_oneY", 10000., sqrt(2*gap*(10000+gap-m*m/(10000+gap)))/v, 0)
g2, c2, a2, shift = run("matched_opposite", N0, sqrt(2*gap*(N0+m+gap))/v, -1)
assert max(abs(g1-gap),abs(g2-gap))<1e-10
assert ca<c1<c2 and aa**2>a1**2>a2**2==0
assert abs(shift(gap)/ca-1)<1e-6
print(f"opposite_with_shift_ct_mm={shift(gap):.5f} unshifted_relative_change={c2/ca-1:.6f}")
