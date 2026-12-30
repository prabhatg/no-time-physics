"""Wolf et al. (2019), displacement data and manual Fig. 3a readout.
Offline, standard library. Run python3 ioncheck.py. See ion-audit.md.
"""
from math import exp, log, pi, sqrt, erfc, acos
from statistics import NormalDist

# Published experimental summaries (1 standard deviation, Fig. 2a).
ALPHA = .59
FI = ((2.36, .30), (5.37, .63))
OMEGA = 2*pi*1.89e6
DRIVE = 1.6
ALLAN_HZ = (5.8, 3.6)
# Fig. 3a marker rows, upper left origin, local crop enlarged x2.5.
# Columns are center, -0.8 kHz, +0.8 kHz. See audit for coordinates.
ROWS = ((55, 301, 261), (172, 554, 572))
Y0, Y1 = 700, 29
TAIL_CAP = .10  # deliberately loose cap on true vacuum offset before stress

def binary_fi(a, n):
    x = a*a
    l, dl = [(1, 0), (1-x, -1)][n]
    p = exp(-x)*l*l
    slope = 2*a*exp(-x)*(2*l*dl-l*l)
    return slope*slope/(p*(1-p))

def compare():
    cutoff = NormalDist().inv_cdf(1-.05/3/2/2)
    print('Normal reference, two comparisons cutoff %.8f' % cutoff)
    (u,du), (v,dv) = FI
    for label,delta,sig in [
            ('equal FI independent',v-u,sqrt(du**2+dv**2)),
            ('equal FI maximum sd',v-u,du+dv),
            ('n1 vs 4',v-4,dv),
            ('descriptive n1 vs 3*n0 indep',v-3*u,sqrt(dv**2+9*du**2))]:
        z = delta/sig
        print('%s diff %.6f sd %.6f z %.6f p2 %.8g' %
              (label, delta, sig, z, erfc(abs(z)/sqrt(2))))
    print('FI ratio %.6f, Allan minima ratio %.6f' % (v/u, ALLAN_HZ[0]/ALLAN_HZ[1]))
    for n in range(2):
        fq = 4*(2*n+1)
        fa = binary_fi(ALPHA,n)
        print('n=%d F_a^Q %g F_binary^ideal %.9f F_T^Q(1.6) %.9g s^-2' %
              (n, fq, fa, (OMEGA*DRIVE)**2*fq))
        assert FI[n][0] < fa < fq
    assert abs(binary_fi(ALPHA,0)-4*ALPHA**2/(exp(ALPHA**2)-1)) < 1e-12

def marker_data():
    return [tuple((Y0-row)/(Y0-Y1) for row in series) for series in ROWS]

def return_test():
    (c0,m0,p0),(c1,m1,p1) = marker_data()
    print('Fig3a center minus plus', marker_data())
    a0, a1 = (m0+p0)/2, (m1+p1)/2
    print('Mirrored means %.6f %.6f' % (a0,a1))
    for eps in [0,.04,.08]:
        bmax = TAIL_CAP+eps
        lower = (a0-eps-bmax)/(min(1,c0+eps)-bmax)
        upper = (a1+eps)/(c1-eps)
        print('eps %.2f r0>=%.6f r1<=%.6f gap %.6f' %
              (eps,lower,upper,lower-upper))
        assert lower>upper
    for b0 in (0,.04,.08):
        r0 = (a0-b0)/(c0-b0)
        r1 = r0*(1+log(r0))**2
        b1 = (a1-r1*c1)/(1-r1)
        print('b0 %.2f r0 %.6f r1(ideal) %.6f implied b1 %.6f' %
              (b0,r0,r1,b1))
        assert abs(exp(log(r0))*(1+log(r0))**2-r1) < 1e-12
    # For a binary population response, length >= endpoint distance
    # on the interval from 0 to either + or - 800 Hz.
    for eps in (0,.08):
        angle = acos(sqrt(a1+eps))-acos(sqrt(c1-eps))
        print('eps %.2f red max F_f lower bound %.9g Hz^-2' %
              (eps, (2*angle/800)**2))

if __name__ == '__main__':
    compare()
    return_test()
