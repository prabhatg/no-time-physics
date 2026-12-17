# C1: Does "longest chain" measure proper time, or a preferred coordinate time?
# Compare a Poisson sprinkling of 1+1 Minkowski with the product of two chains (Z^2 in null coords).
# Null coords u=(t+x)/sqrt2, v=(t-x)/sqrt2, tau^2 = 2*u*v. Boost: u->u e^eta, v->v e^-eta.
import numpy as np, math
rng=np.random.default_rng(20261215)
def longest_chain(U,V):
    # points sorted by u; chain = strictly increasing in both u and v -> LIS on v
    o=np.argsort(U); v=V[o]
    import bisect
    tails=[]
    for x in v:
        i=bisect.bisect_left(tails,x)
        if i==len(tails): tails.append(x)
        else: tails[i]=x
    return len(tails)
rho=1.0; tau=60.0
print("Sprinkling, density 1, interval of proper time tau=60 between p=(0,0) and q at rapidity eta")
print(" eta   E[points]   points(mean)  chain(mean+-sd)  chain/(sqrt(2 rho) tau)")
for eta in [0,0.5,1.0,1.5,2.0]:
    uq=tau/math.sqrt(2)*math.exp(eta); vq=tau/math.sqrt(2)*math.exp(-eta)
    area=uq*vq  # du dv measure; Minkowski area = uq*vq (Jacobian 1 for these null coords)
    Ls=[];Ns=[]
    for trial in range(40):
        n=rng.poisson(rho*area)
        U=rng.uniform(0,uq,n); V=rng.uniform(0,vq,n)
        Ls.append(longest_chain(U,V)+1); Ns.append(n)   # +1 counts the endpoint step
    Ls=np.array(Ls)
    print(f" {eta:3.1f}  {rho*area:9.1f}  {np.mean(Ns):10.1f}  {Ls.mean():7.2f}+-{Ls.std():5.2f}   {Ls.mean()/(math.sqrt(2*rho)*tau):.3f}")
print()
print("Product of two chains (unit lattice in null coords), same proper time tau=60")
print(" eta   a    b    points (a+1)(b+1)  longest chain a+b   (a+b)/(sqrt2 tau)   cosh(eta)")
for eta in [0,0.5,1.0,1.5,2.0]:
    a=round(tau/math.sqrt(2)*math.exp(eta)); b=round(tau/math.sqrt(2)*math.exp(-eta))
    print(f" {eta:3.1f} {a:4d} {b:4d}   {(a+1)*(b+1):8d}           {a+b:6d}          {(a+b)/(math.sqrt(2)*tau):.3f}          {math.cosh(eta):.3f}")
print()
print("Reading: on the lattice the point count tracks volume (ab ~ tau^2/2, boost-invariant up to rounding),")
print("but the longest chain is u+v = sqrt2 * t, the coordinate time of the lattice frame (grows as cosh eta).")
print("In the sprinkling the chain stays ~ 2 sqrt(N) at every rapidity: time comes from counting, with no frame.")
# Links (irreducible relations) per element: lattice has exactly 2 future links; sprinkling has unbounded links.
print()
print("Future links per element (nonlocality cost of a frame-free order):")
for N in [200,800,3200]:
    U=rng.uniform(0,1,N); V=rng.uniform(0,1,N)
    # count links from points in the central region to avoid boundary bias
    o=np.argsort(U); U=U[o]; V=V[o]
    links=[]
    for i in range(N):
        if not (0.2<U[i]<0.4 and 0.2<V[i]<0.4): continue
        fut=[j for j in range(i+1,N) if V[j]>V[i]]
        # j is a link if no k in fut with U[i]<U[k]<U[j], V[i]<V[k]<V[j]
        c=0
        minv=np.inf
        for j in fut:  # sorted by U: j is a link iff V[j] < min V of earlier future points
            if V[j]<minv: c+=1; minv=V[j]
        links.append(c)
    print(f"  N={N:5d}  mean future links {np.mean(links):6.2f}   (2D expectation grows like ln N)")
