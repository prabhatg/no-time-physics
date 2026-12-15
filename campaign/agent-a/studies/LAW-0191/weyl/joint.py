"""Shared order witnesses. Generation of histories only uses floating point.
All acceptance tests below use the fixed integer coordinates or relations."""
from verify import history,get,np,Q
from fractions import Fraction as F
from math import factorial
def gate(n):
    p,r=get(4,n,0)
    history(n,1) # agreement of exact and sampled relations
    X=np.rint(p*Q).astype('int64')
    # Select first four-event interval with spacelike alternatives.
    for i,j in zip(*np.where(r)):
        m=np.flatnonzero(r[i]&r[:,j])
        if len(m)==2 and not r[m[0],m[1]]:break
    a,b=map(int,m)
    assert not r[b,a] and not r[a,b] and list(m)==np.flatnonzero(r[i]&r[:,j]).tolist()
    # Exact component count for the integration datum.
    A=r|r.T
    unseen=set(range(n)); components=0
    while unseen:
        components+=1
        stack=[unseen.pop()]
        while stack:
            v=stack.pop()
            more=unseen.intersection(np.flatnonzero(A[v]))
            unseen.difference_update(more);stack.extend(more)
    # Hasse Laplacian of a unit point lapse on the FULL order.
    u=np.flatnonzero(r[i]);v=np.flatnonzero(r[:,i])
    neigh=[t for t in u if not any(r[i]&r[:,t])]+[t for t in v if not any(r[t]&r[:,i])]
    assert a in neigh and b in neigh
    f=[int(t==i) for t in range(n)]
    c=[len(neigh)*f[t]-int(t in neigh) for t in range(n)]
    assert sum(c)==0
    curv=[sum((x+z*y)**2 for x,y in zip(f,c)) for z in (0,1)]
    assert curv==[1,(1+len(neigh))**2+len(neigh)]
    # Nonzero signed area test in the shared (t,x) field.
    def w(u,v):return int(X[u,0])*int(X[v,1])-int(X[v,0])*int(X[u,1])
    flux=F(13*(w(i,a)+w(a,j)-w(i,b)-w(b,j)),20*Q*Q)
    assert 0<abs(flux)<6
    # rational visibility calibration with real and imaginary components
    x,y=F(3,5),F(4,5)
    assert x*x+y*y==1
    plus=((1+x)**2+y*y)/4
    assert plus==F(4,5) and (1+2*x)/3==F(11,15)
    assert plus**2+(1-plus)**2==F(17,25)
    print(n,i,a,b,j,components,len(neigh),curv[1],flux,plus)
for n in (128,256,512,1024):gate(n)
def attack(n,k,l,c):
    p,r=get(4,n,0)
    X=np.rint(p*Q).astype('int64')
    u=[int(t-x) for t,x in X[:,:2]]
    h=round((2*np.pi/(3*n))**.25*Q)
    J=sorted((j for j in range(n) if sum(map(int,r[:,j]))>=k),key=lambda j:(u[j],j))[:l]
    A={i for j in J for i in range(n) if r[i,j]}
    assert len(J)==l and len(A)>0
    def test(b):
        v=[2*h*b+1000*(c*100000-u[j]) for j in J]
        assert min(v)>0
        return F(sum(t*t for t in v),10**6*sum((u[i]-c*100000)**2 for i in A))
    lo,hi=test(2718),test(3500)
    assert hi>1 and (lo>1)==((n,k)!=(1024,128))
    print(n,k,l,c,len(A),lo,hi)
assert sum(F(1,factorial(j)) for j in range(8))>F(2718,1000)
for row in [(128,24,3,77),(256,30,3,54),(256,32,2,55),(512,49,30,72),(512,64,30,83),(1024,85,62,72),(1024,128,31,71)]:attack(*row)
