"""Independent thermal equilibrium check. All 256 labelled assignments are used."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
import numpy as np

n = 4
D, B = 6., .04
states = [tuple(y.count(i) for i in range(n)) for y in product(range(n), repeat=n)]
K = np.array(states)
p = 1/(1+np.arange(n+1))
H = np.diag([0., D])
I = np.eye(2)
rho = np.diag([1., np.exp(-D)])/(1+np.exp(-D))
P = [I]
t = np.tanh(D/2)
for prob in p[1:]:
    q = (prob-rho[1,1])/t
    assert 0 < q < 1
    z = np.sqrt([q, 1-q])
    P.append(np.outer(z,z))
P = np.array(P)
assert abs(P@P-P).max() < 1e-11
assert abs(np.trace(rho@P,axis1=1,axis2=2)-p).max() < 1e-11

# First three isothermal free-energy derivatives at fixed k and a=0.
s = 2*P[:,0,0]-1
u = 1-t*t
Y = u*s*s/4 + t*(1-s*s)/(2*D)
J = (-3*t*s*(1-s*s)/(2*D**2)+3*u*s*(1-s*s)/(4*D)-u*t*s**3/4)
heat = D*t*(1-s*s)/2
Y[0] = J[0] = 0.
assert np.all(Y >= 0)
print("k p q susceptibility third injected_energy")
for k in range(n+1):
    A = P[k]
    after = A@rho@A+(I-A)@rho@(I-A)
    assert abs(heat[k]-np.trace(H@(after-rho))) < 1e-11
    print(k,*("%.11f"%v for v in [p[k], A[0,0], Y[k], J[k], heat[k]]))
print("sites assignments mean_p extra_softening mean_heat",n,len(K),
      *("%.12f"%arr[K].mean() for arr in [p,Y,heat]))
assert Y[K].mean()>0 and heat[K].mean()>0

def Fmom(a):
    f = [tuple(F(1,k+1)+a*(k-1) for k in y) for y in states]
    mu = sum(z[0] for z in f)/len(f)
    def moment(r):
        return sum(prod(x-mu for x in row[:r]) for row in f)/len(f)
    return mu, moment(2), moment(3), moment(4)-3*moment(2)**2

def exact(e,a,vac=False):
    # Direct diagonalization for every k, every site. Trace the entire ensemble.
    X = K if not vac else np.zeros((1,n),int)
    f = P[X]+a*(X[:,:,None,None]-1)*I
    h = H+e[None,:,None,None]*f
    ev,U = np.linalg.eigh(h)
    w = np.exp(-ev)
    z = w.sum(2)
    loads = (np.diagonal(U.transpose(0,1,3,2)@f@U,axis1=2,axis2=3)*w).sum(2)/z
    prob = z.prod(1)
    prob /= prob.sum()
    return prob@loads+B*e,prob@X

def coeff(a,r):
    x = (p[K]+a*(K-1))@r
    x -= x.mean()
    y = Y[K]@(r*r)
    z = J[K]@(r**3)
    return np.array([B-(x*x).mean()/n, B-((x*x).mean()+y.mean())/n,
                    -((K@r)*x).mean()/n,
                    ((x**3).mean()+3*(x*y).mean()+z.mean())/n])

def centered(a,r,h):
    f0 = exact(r*0,a)[0]
    f,k = exact(h*r,a)
    g,l = exact(-h*r,a)
    return np.array([(f-g)@r/(2*h*n),(k-l)@r/(2*h*n),(f+g-2*f0)@r/(h*h*n)])

def rectangle(a,h,arity,vac=False,pair=False,triple=0.):
    out = 0.
    for signs in product([-1.,1.],repeat=arity-1):
        e = np.zeros(n)
        e[1:arity] = np.array(signs)*h
        y = exact(e,a,vac)[0][0]
        if pair: # Extra stress from a local energy and a sum of pair energies.
            y += .7*e[0]**2 + sum(np.sin(x)+.31*x**2 for x in e[1:])
        y += triple*sum(x*z for x,z in combinations(e[1:],2))
        out += prod(signs)*y
    return out/(2*h)**(arity-1)

modes = {'uniform':np.ones(n), 'alternating':np.array([1.,-1.,1.,-1.]),
         'asymmetric':np.array([3.,-1.,-1.,-1.])/np.sqrt(3)}
slopes = [F(0),F(47,80)]
results = []
for A in slopes:
    a = float(A)
    mu,c2,c3,c4 = Fmom(A)
    print("load",A,"mean, distinct cumulants 2 3 4",mu,c2,c3,c4)
    r0 = p[K]+a*(K-1)
    dc = r0-r0.mean(axis=0)
    matrix = np.eye(n)*(B-Y[K].mean())-dc.T@dc/len(K)
    mixed = -(K-1).T@dc/len(K)
    results.append((matrix,mixed,c3,c4))
    print("mode mean_gate_stiffness thermal_stiffness count_slope thermal_curvature")
    for name,r in modes.items():
        c = coeff(a,r)
        print(name,*("%.11f"%x for x in c))
        for h in [.002,.001]:
            v = centered(a,r,h)
            err = abs(c[1:]-v)
            print("errors under 2e-7", h, bool(err.max() < 2e-7))
            if h==.001: assert err.max()<1e-5
    for order,target,hs in [(3,c3,[.002,.001]),(4,-c4,[.01,.005])]:
        for h in hs:
            val = rectangle(a,h,order)
            bg = rectangle(a,h,order,pair=True)
            print("distinct derivative",order,h,"target, raw, extra pair",
                  *("%.10f"%x for x in [float(target),val,bg]))
            if h==hs[-1]:assert max(abs(x-float(target)) for x in [val,bg])<1e-5
(X,Q,C,R),(Y2,Q2,C2,R2) = results
assert np.max(abs(X-Y2))<1e-11 and np.max(abs(Q+Q2))<1e-11
assert np.max(abs(Q))>0 and abs(C2-C)>1e-5
r = modes['asymmetric']
b = float(slopes[1])
c = (coeff(0,r)[3]-coeff(b,r)[3])*4/sum(r**3)
print("local cubic host coefficient to spoof original at reflected load %.12f"%c)
total = 0
for row in product(range(-2,3),repeat=4):
    if sum(row)!=0 or not any(row): continue
    x = np.array(row,float)
    x /= np.mean(x*x)**.5
    gap = coeff(0,x)[3]-coeff(b,x)[3]-c*np.mean(x**3)
    assert abs(gap)<1e-11
    total += 1
print("exact-to-tolerance fixed-volume spoofs",total)
bias = float(C-C2)
h = .001
raw = rectangle(b,h,3,triple=bias)
zero = rectangle(b,h,3,vac=True,triple=bias)
print("three-body spoof, empty, corrected","%.10f"%raw,"%.10f"%zero,"%.10f"%(raw-zero))
assert abs(raw-float(C))<1e-5 and abs(raw-zero-float(C2))<1e-5
print("fourth distinct derivative with spoof %.10f"%rectangle(b,.005,4,triple=bias))
# Exploratory precision check. Raw rectangle of four mean stresses.
print("h direct reflected gap sufficient independent samples per corner at 99pct")
Rmax = 1+3*b
for h in [.001,.1,.25,.5]:
    direct, refl = [rectangle(a,h,3)*4*h*h for a in (0.,b)]
    sep = abs(direct-refl)
    print(h,*("%.4g"%x for x in [direct,refl,sep]),
          "%.3g"%(8*Rmax**2*np.log(200)/sep**2))

# Exploratory finite-canonical contrast. Integer weights for the 64-cell test.
from math import comb, lcm, sqrt

def cubic(L,N,m):
    lam = N//L
    assert lam*L==N and L>=4
    A = L**N
    raw = lcm(*range(1,N+2))
    D = A*raw
    q = [raw*min(i+1,m)//(i+1) for i in range(N+1)]
    p = [comb(N,i)*(L-1)**(N-i) for i in range(N+1)]
    mu = sum(t*s for t,s in zip(p,q))
    x = [k-lam for k in range(N+1)]
    slope = L*sum((q[i+1]-q[i])*comb(N-1,i)*(L-1)**(N-1-i) for i in range(N))
    y = [f*A-mu-slope*z for f,z in zip(q,x)]
    assert sum(v*w for v,w in zip(y,p))==sum(v*w*z for v,w,z in zip(y,p,x))==0
    # Exponential convolution of two labelled occupancy lists.
    def conv(a,b):
        z = []
        for j in range(N+1):
            s = 0
            c = 1
            for i in range(j+1):
                s += c*a[i]*b[j-i]
                c = c*(j-i)//(i+1)
            z.append(s)
        return z
    def moment(a,b,c):
        left = conv(a,b)
        right = conv(c,[pow(L-3,k) for k in range(N+1)])
        return sum(comb(N,i)*left[i]*right[N-i] for i in range(N+1))
    def branch(sign):
        z = [v+sign*slope*w for v,w in zip(y,x)]
        return F(moment(z,z,z),D**3*A)
    pos,neg = branch(1),branch(-1)
    d = F(slope,D)
    leading = -4*lam*d**3/L**2
    residual = -6*d*F(moment(x,y,y),D*D*A)
    assert neg-pos==leading+residual
    var = F(sum(w*v*v for w,v in zip(p,y)),D*D*A)
    xy2 = F(sum(w*(v*z)**2 for w,v,z in zip(p,y,x)),D*D*A)
    bound2 = (12*d/((L-2)*(L-1)**2))**2*var*xy2
    assert residual**2<=bound2
    print("canonical distinct cubic L N m",L,N,m)
    print("d direct reflected gap leading correction bound",
          *("%.12g"%float(c) for c in [d,pos,neg,neg-pos,leading,residual,sqrt(bound2)]))
    return pos,neg
assert cubic(4,4,1)==(C,C2)
cubic(64,512,4)
