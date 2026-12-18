# B checks for LAW-0296 (#631)
import numpy as np, itertools, sympy as sp
roots=np.array([v for v in itertools.product([-1,0,1],repeat=4) if sum(abs(c) for c in v)==2])
half=roots[:12] if False else np.array([r for r in roots if tuple(r)>tuple(-r)])
print("1. Naive D4 Dirac zeros: v(p) = sum over 12 root pairs of r sin(p.r) = 0")
# Brillouin zone: R^4 / (2 pi D4*), D4* = Z^4 u (Z^4 + (1/2)^4). Zeros satisfy a polynomial system; search on a fine grid plus Newton.
def v(p): return (half*np.sin(half@p)[:,None]).sum(0)
def J(p): return (half[:,:,None]*half[:,None,:]*np.cos(half@p)[:,None,None]).sum(0)
rng=np.random.default_rng(3); sols=[]
def reduce(p):
    # reduce mod 2 pi D4*: D4* basis
    B=2*np.pi*np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[.5,.5,.5,.5]]).T
    c=np.linalg.solve(B,p); c=c-np.floor(c+1e-9); return B@c
for _ in range(60000):
    p=rng.uniform(0,2*np.pi,4)
    for it in range(40):
        try: dp=np.linalg.lstsq(J(p),-v(p),rcond=None)[0]
        except Exception: break
        p=p+dp
        if np.linalg.norm(dp)<1e-12: break
    if np.linalg.norm(v(p))<1e-10:
        q=reduce(p)
        if not any(np.allclose(np.mod(q-s+np.pi,2*np.pi)-np.pi,0,atol=1e-6) for s in sols):
            # also check isolated (Jacobian full rank)
            sols.append(q)
rk=[np.linalg.matrix_rank(J(s),tol=1e-8) for s in sols]
print(f"   distinct zeros found in the Brillouin zone: {len(sols)}; Jacobian ranks: {sorted(set(rk))} (A: 72 naive zeros)")
print("2. Sextic structure of the D4 nearest-neighbour scalar kernel (1/6) sum_r (1 - cos p.r):")
P=sp.symbols('p0:4'); p2=sum(x*x for x in P)
S6=sp.expand(sum(sum(int(r[i])*P[i] for i in range(4))**6 for r in roots))
S6n=sp.expand(sum(x**6 for x in P)); S42=sp.expand(sum(P[i]**4*P[j]**2 for i in range(4) for j in range(4) if i!=j))
a,b=sp.symbols('a b'); sol=sp.solve(sp.Poly(S6-a*p2**3-b*S6n,*P).coeffs(),[a,b],dict=True)
print("   sum over 24 roots of (p.r)^6 =",sol)
# Euclidean kernel K = (1/6) sum (1-cos) = p^2 - (p^2)^2/12 + (1/(6*720)) S6
E,k=sp.symbols('E k',positive=True)
for name,n in [('axis',(1,0,0)),('face diagonal',(1,1,0)),('body diagonal',(1,1,1))]:
    n=np.array(n)/np.linalg.norm(n)
    sub={P[0]:sp.I*E,P[1]:k*sp.nsimplify(n[0]),P[2]:k*sp.nsimplify(n[1]),P[3]:k*sp.nsimplify(n[2])}
    K=sp.expand((p2-p2**2/12+S6/(6*720)).subs(sub))
    # solve E = k + c k^5
    c=sp.symbols('c'); eq=sp.series(K.subs(E,k+c*k**5),k,0,7).removeO()
    cs=sp.solve(sp.expand(eq).coeff(k,6),c)
    print(f"   {name}: E = k + ({cs[0]}) k^5, group velocity deficit coefficient {-5*cs[0]} (k^4)")
