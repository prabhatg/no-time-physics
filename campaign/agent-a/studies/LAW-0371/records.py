"""A causal two-way instrument for a pair of stationary clocks."""
from itertools import product
from math import sqrt, isclose
from numpy.polynomial.legendre import leggauss

S = 2**24
rates = (.98, 1., 1.02)
grid = tuple(product(rates, rates, (5., -3.), (-7., 6.), (-.2, 0., .2)))
G = 2.
guard = 1. + 128/1024

def stamp(x):
    t = round(S*x)
    assert -(2**31) <= t < 2**31
    return t/S

def decode(msg, quantize):
    # Data available at Y following two X->Y and one Y->X packets.
    x0, y0, yr, xr, x1, y1, xt = msg
    q = (y1-y0)/(x1-x0)
    F = y0-q*x0
    R = yr-q*xr
    C = (F+R)/2
    edge = quantize(C+q*xt+G*sqrt(q))
    # Ruler assumes null signals on this exact optical path.
    L_y = (F-R)/2
    return q, C, edge, L_y

def trial(nx, ny, u, v, shift, mode='nominal', quantize=stamp):
    # Coordinate time zero is defined by X's chosen starting tick.
    common = .001 if mode == 'common' else 0.
    asym = .00005 if mode == 'asymmetric' else 0.
    fwd, rev = 1 + shift + common + asym, 1 - shift + common - asym
    t0, tr = fwd, fwd + 2/ny
    txr, t1, tt = tr + rev, 8/nx+fwd, 16/nx
    # Arrival of packet fronts. No delayed send using the opposite clock.
    assert (tr-t0)*ny > guard
    assert (8/nx-txr)*nx > guard
    if mode == 'missing':
        return None # no speculative edge
    msg = tuple(map(quantize, (u,v+ny*t0,v+ny*tr,u+nx*txr,u+8,v+ny*t1,u+16)))
    q, C, edge, Ly = decode(msg, quantize)
    drift = 1.00002 if mode == 'drift' else 1.
    te = t1+(edge-(v+ny*t1))/(ny*drift)
    assert (tt-t1)*ny*drift > guard and (te-tt-fwd)*ny*drift > guard/8
    true_gate = sqrt(nx*ny)*(te-tt-shift)
    lin_length = Ly*(1+1/q)/2
    return true_gate/G-1, lin_length/((nx+ny)/2)-1, msg, (q,C,edge,Ly), te

def score(errors):
    e = [abs(x)*1.e6 for x in errors]
    return '%d %.6f %.6f' % (sum(x<2 for x in e),min(e),max(e))

for mode in ('nominal','common','asymmetric','drift','missing'):
    results = [trial(*args, mode=mode) for args in grid]
    delivered = [r for r in results if r is not None]
    if not delivered:
        print(mode,'0 delivered',len(results),'misses')
        continue
    print(mode,'delivered',len(delivered),'gate n/min/max abs ppm',score([r[0] for r in delivered]),
          'linear ruler n/min/max abs ppm',score([r[1] for r in delivered]))
    expect_t = mode in ('nominal','common')
    assert all((abs(r[0])<2e-6)==expect_t for r in delivered)
    assert all((abs(r[1])<2e-6)==(mode!='common') for r in delivered)

for nx, ny, u, v, A in grid:
    ref = trial(nx,ny,u,v,A,quantize=float)
    zero = trial(nx,ny,0.,0.,A,quantize=float)
    assert abs(ref[4]-zero[4]) < 1.e-12 and abs(ref[0]) < 1.e-12
print('unrounded physical schedule invariant',len(grid))

def spatial(args, a, b):
    nx, ny, u, v, A = args
    _, _, msg, (q, C, edge, Ly), te = trial(*args)
    # Extra endpoint at half the optical length, using a separate channel.
    nz = (nx+ny)/2+a
    zt = (.5+A/2, 8/nx+.5+A/2)
    zm = tuple(stamp(3.+nz*t) for t in zt)
    for t in zt:
        latest_y = t + guard/nz + .5+A/2 + guard/ny
        assert latest_y < 16/nx
    qz = (zm[1]-zm[0])/(msg[4]-msg[0])
    est2 = Ly*(1+1/q)/2
    est3 = Ly*(1+4*qz+q)/(6*q)
    actual = (nx+ny)/2+2*a/3+8*b/15
    N = (1-s)*nx + s*ny + 4*a*s*(1-s) + 16*b*s*(1-s)*(2*s-1)**2
    assert isclose(actual, float(w@N), rel_tol=0, abs_tol=1.e-12)
    return (est2/actual-1, est3/actual-1, msg+zm)

s, w = leggauss(8)
s, w = .5*(s+1), .5*w
for a,b in ((0.,0.),(.003,0.),(.003,.003)):
    r = [spatial(g,a,b) for g in grid]
    print('spatial',a,b,'endpoints n/min/max abs ppm',score([i[0] for i in r]),
          'midpoint n/min/max abs ppm',score([i[1] for i in r]))
    assert all((abs(i[0])<2e-6)==(a==0) and (abs(i[1])<2e-6)==(b==0) for i in r)
    if a and not b:
        previous = r
    if b:
        assert all(i[2]==j[2] for i,j in zip(r,previous))
        print('indistinguishable quadratic and quartic',len(r))

# Affine offset maps between three stationary recorders.
def edge(nx,ny,u,v,A):
    _,_,_,(q,C,_,_),_ = trial(nx,ny,u,v,A,quantize=float)
    return lambda x: q*x+C
for ny,nz in product(rates,repeat=2):
    xy = edge(1.,ny,5.,-7.,.04)
    yz = edge(ny,nz,-7.,3.,.04)
    zx = edge(nz,1.,3.,5.,.04)
    xz = edge(1.,nz,5.,3.,-.04)
    for x in (0., 5., 21.):
        assert abs(zx(yz(xy(x)))-x-.12) < 1.e-12
        assert abs((yz(xy(x))-xz(x))/nz-.12) < 1.e-12
print('triangle and routed substitution, starting-clock shift +0.12, 27/27')

# Exploratory power-mean transfer at the main evaluator's request.
def power(x,y):
    return ((x**(-8)+y**(-8))/2)**(-1./8)

new, stale = [], []
for args in grid:
    nx,ny,u,v,A = args
    _,_,msg,(q,C,edge,Ly),te = trial(*args)
    edge8 = stamp(C+q*msg[-1]+G*q/power(1.,q))
    te8 = (edge8-v)/ny
    assert te8>16/nx+1+A
    new.append((te8-16/nx-A)*power(nx,ny)/G-1)
    stale.append((te-16/nx-A)*power(nx,ny)/G-1)
    assert abs(new[-1])<2.e-6
    assert (abs(stale[-1])<2.e-6)==(nx==ny)
print('exploratory eta=-8 n/min/max abs ppm',score(new),'geometric edge on same target',score(stale))
