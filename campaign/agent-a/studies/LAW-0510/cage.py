"""LAW-0510. Run offline with Python 3, NumPy and SciPy. Units MHz and us."""
from itertools import combinations_with_replacement
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

# Martinez et al. https://arxiv.org/pdf/2303.02170 tables S1 and S2.
# L,T,B,R vertex order. Signed LT, LB, RT, RB edges (gauge choice).
edges = [(0, 1), (0, 2), (3, 1), (3, 2)]
hops = np.array([[11.879, 11.792, 11.587, 11.734],
                 [11.781, 11.884, -11.736, 11.238]])
ec = np.array([[158.10, 157.90, 157.80, 157.26],
               [157.30, 157.56, 158.91, 158.40]])
dec = np.array([[.06, .05, .05, .04], [.02, .03, .05, .07]])
t1 = np.array([[[42.4,42.2,44.1,48.5], [50.6,43.6,50.4,44.0]],
               [[32.6,22.9,32.8,19.2], [27.3,28.1,27.9,27.8]]])
t2 = np.array([[[2.95,2.11,3.44,3.08], [2.94,1.82,1.96,3.47]],
               [[1.41,.89,1.56,1.30], [1.59,.90,1.05,1.84]]])

# Upper experimental traces alone. Coordinates on enlarged crops, see cage.md.
# First and last visible peaks used, number of intervals, axis span in px, us.
single = [(107,666,7,564,.3), (754,1257,9,564,.3)]  # R then L
pair = [(103,502,5,531,2.), (736,1067,4,531,2.)]    # R both
# Inset Fig 3b x ticks 0, .3us, y ticks 0,1 and first lobe center x,y.
x0,x3,y0,y1,xp,yp = 1061,1339,361,259,1200,292

def period(mark, dx, half=False):
    x,y,n,span,units = mark
    k = units / n / (2 if half else 1)
    return np.array([k*(y-x)/span, k*(y-x-2*dx)/(span+4),
                     k*(y-x+2*dx)/(span-4)])

def full(h,u,number):
    """Pair resonances aligned. u holds positive |U| values."""
    states = [np.bincount(x,minlength=4) for x in
              combinations_with_replacement(range(4), number)]
    H = np.zeros((len(states),len(states)))
    for col,s in enumerate(states):
        H[col,col] = .5*u@(s*(2-s)) if number==2 else 0.
        for (a,b),j in zip(edges,h):
            for i,k in [(a,b),(b,a)]:
                if s[i]:
                    r = s.copy()
                    r[i] -= 1
                    r[k] += 1
                    row = next(p for p,z in enumerate(states) if np.array_equal(z,r))
                    H[row,col] = -j*np.sqrt(s[i]*(1+s[k]))
    assert np.allclose(H,H.T)
    return H

def second(h,u,once):
    H = np.zeros((4,4))
    for (a,b),j in zip(edges,h):
        v = -4*j*j/(u[a]+u[b])
        H[a,b] = H[b,a] = v*(np.sign(j) if once else 1)
        H[a,a] += v
        H[b,b] += v
    return H

def pop(H,t,site=-1):
    e,v = np.linalg.eigh(H)
    return abs((v[0]*v[site]) @ np.exp(-2j*np.pi*np.outer(e,t)))**2

def damp(H,t,loss,ramsey):
    # Reduced 4-state Markov sensitivity. Decayed particles leave this sector.
    I = np.eye(4)
    rates = np.add.outer(1/ramsey,1/ramsey)
    np.fill_diagonal(rates,1/loss)
    L = -2j*np.pi*(np.kron(H,I)-np.kron(I,H)) - np.diag(rates.ravel())
    d,v = np.linalg.eig(L)
    return np.real((v[-1]*np.linalg.inv(v)[:,0]) @ np.exp(np.outer(d,t)))

def anharm(c):
    # Sensitivity to higher cosine terms at a 4450 MHz 01 transition.
    def levels(ej):
        return eigh_tridiagonal(4*c*np.arange(-20,21)**2,
                                np.full(40,-ej/2),select='i',
                                select_range=(0,2),eigvals_only=True)
    ej = brentq(lambda e: np.diff(levels(e))[0]-4450, 5000,35000)
    return -np.diff(levels(ej),2)[0]

def peak(t,p):
    i = np.argmax(p)
    return f"{t[i]*1000:.3f} ns, p={p[i]:.5f}"

# Closed-form tests, including pi cancellation.
s = np.linspace(0,1,401)
for pi in (0,1):
    j0 = np.array([1,1,1-2*pi,1])
    H0 = full(j0,np.ones(4),1)
    assert np.max(abs(pop(H0,s)-(1-pi)*np.sin(2*np.pi*s)**4)) < 1e-12
    if pi:
        assert np.allclose(pop(H0,s,0), np.cos(2*np.pi*np.sqrt(2)*s)**2)
    assert np.allclose(pop(second(j0,2*np.ones(4),False),s),np.sin(2*np.pi*s)**4)

np.set_printoptions(precision=4)
ts = .3*(xp-x0)/(x3-x0)
print(f"Inset pi pair R center {ts*1e3:.1f} ns, p~{(y0-yp)/(y0-y1):.3f}")
for k,h in enumerate(hops):
    u = ec[k]
    j = np.mean(abs(h))
    tau = .25/j
    T = u.mean()/(8*j*j)
    dT = T*np.hypot(np.linalg.norm(dec[k])/4/u.mean(),2*.0005/j)
    A = (np.sqrt(2) if k else 2)*tau
    print("\nFlux",["0","pi"][k],f" J={j:.4f} MHz, tau={tau*1e3:.4f} ns")
    print(f"single period {A*1e3:.4f} ns, f={1/A:.4f} MHz, "
          f"calibration sd {1/A*.0005/j:.5f} MHz")
    a = period(single[k],5)
    b = period(pair[k],9,True)
    print("read period ns [center,low,high]",1e3*a,"MHz",1/a[[0,2,1]])
    print(f"pair first peak {T*1e3:.4f} ns calibration sd {dT*1e3:.4f} ns")
    print("read pair half-period ns [center,low,high]",1e3*b)
    print(f"ratio pair/single periods predicted {2*T/A:.4f}, measured {2*b[0]/a[0]:.4f}")
    H = full(h,u,1)
    t = np.linspace(0,9*tau,4001)
    print("single R through 9 swaps",peak(t,pop(H,t)),
          "Markov",peak(t,damp(H,t,t1[0,k],t2[0,k])))
    w = np.linspace(.65*T,1.35*T,4001)
    for name,v in [('capacitor',u),('cosine',np.array([anharm(c) for c in u]))]:
        Q = full(h,v,2)
        trace = pop(Q,w)
        idx = np.flatnonzero((trace[1:-1]>trace[2:]) &
                             (trace[1:-1]>trace[:-2]))+1
        high = idx[trace[idx] >= .95*trace.max()]
        print(name,f"mean |U| {v.mean():.3f} MHz, full R",peak(w,trace),
              "local maxima",len(idx),"near-tied (95%) ns",w[high]*1000)
        print("full R at inset center",f"{pop(Q,[ts])[0]:.4f}")
        # Diagnostic for the measured peak spacing. Restrict to the four
        # pair-like energies without rescaling their spectral weights.
        e,z = np.linalg.eigh(Q)
        assert e[3] < v.min()/2 < e[4]
        n = pair[k][2]
        r = np.linspace(0,16*T,64001)
        amp = abs((z[0,:4]*z[-1,:4]) @ np.exp(-2j*np.pi*np.outer(e[:4],r)))
        times = r[1:-1][(amp[1:-1]>amp[:-2]) & (amp[1:-1]>amp[2:]) & (amp[1:-1]>.5)]
        print("pair-band half-period ns",f"{1e3*(times[n]-times[0])/(2*n):.3f}")
    for once in (False,True):
        G = second(h,u,once)
        p = damp(G,w,t1[1,k],t2[1,k])
        print("phase",1 if once else 2,"closed",peak(w,pop(G,w)),
              "Markov",peak(w,p),"at 150 ns",
              f"{damp(G,[ts],t1[1,k],t2[1,k])[0]:.4f}")

# Saner et al. https://arxiv.org/pdf/2507.19588 Fig. 4. Broad envelopes of
# blue square groups around Jt/pi = 1/4 and 1/2, page pixel coordinates.
for flux,(a,b),(c,d) in [('0',(198,220),(267,305)),
                         ('pi',(260,301),(260,301))]:
    print(f"Z2 {flux} blue occupation swing {((c-b)/143):.3f} to {((d-a)/143):.3f}")
for spread in (0,.5,1,2,5):
    print(f"U(1) link sd={spread:.1f} minimum short escape "
          f"{(1-2*spread/np.sqrt(1+4*spread**2))/2:.6f}")
