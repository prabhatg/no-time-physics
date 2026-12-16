from check import A,H,solve,fmt
from itertools import combinations
def channels(t,x,y):
    return t*t-x*x-y*y,(t-1)**2-x*x-y*y
tags=[(4+d,1+d/4,A(0)) for d in [A('-.4'),A('.3')]]+[(4+d,A(0),1-d/3) for d in [A('-.2'),A('.5')]]
vals=[channels(*p) for p in tags]
def emit(i,j):
    a,b=tags[i],tags[j]
    dt,dx,dy=[p-q for p,q in zip(a,b)]
    k=dx*dx+dy*dy-dt*dt
    if i//2==j//2:
        assert k<0
        return -k
    assert k>0
    U,V=vals[i][0],vals[j][0]
    z=(U+V+k-((U+V+k)**2-4*U*V).sqrt())/2
    return H(z,U,V)
pairs={ij:emit(*ij) for ij in combinations(range(4),2)}
assert min((m*m if i//2==j//2 else m) for (i,j),m in pairs.items())>A(1)/6 and min(x for p in vals for x in p)>1
def read(e):
    # In units of true PQ². All ratios below use the noisy PQ readout.
    a=(1-e).sqrt();b=(1+e).sqrt()
    f=a.union(b)
    t=[(f*U-f*W+f)/(2*f) for U,W in vals]
    assert t[0]<4<t[1] and t[2]<4<t[3]
    d={}
    for (i,j),m in pairs.items():
        if i//2==j//2:k=-m*f/f
        else:
            U,V=vals[i][0],vals[j][0]
            L=solve(U*a,V*a,m*(1+e),False)/b
            R=solve(U*b,V*b,m*(1-e),True)/a
            k=L.union(R)
        dt=t[i]-t[j]
        d[i,j]=k+dt*dt
    u=(4-t[0])/(t[1]-t[0]);v=(4-t[2])/(t[3]-t[2])
    c=[1-u,u,v-1,-v]
    return -sum(c[i]*c[j]*w for (i,j),w in d.items())
true=read(A(0))
assert true.contains(2) and true.rad()<A('1e-12')
print('motion: log10 expected PQ, radius relative interval, pass')
for n in [6,9,12,15]:
    # 15 Poisson counts. Union bound 30/600, minimum lambda/6.
    e=(18*A(600).log()/10**n).sqrt()
    d=read(e)
    if d>0:
        err=abs((d/2).sqrt()-1).upper()
        print(n,fmt(err),err<A('.01'))
    else:print(n,'open')
# Hidden turn by +0.1 for A. First segment velocity .5, return velocity −1/12.
for j in [0,1]:
    t,x,y=tags[j]
    assert abs((x-A('1.1'))/(t-4))<1
print('bent actual/linear',fmt((A('2.21')/2).sqrt()))
