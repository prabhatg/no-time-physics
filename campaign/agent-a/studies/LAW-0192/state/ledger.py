"""Additional exact gates on the shared histories. Designs and controls, no physical fits."""
import numpy as np
from shared import get,covers
from fractions import Fraction as F
from scipy.sparse.csgraph import connected_components
from z3 import SolverFor,Reals,unsat
a,b,c,d,e,f,g,h=Reals('a b c d e f g h')
def reject(name,*qs):
    p=SolverFor("QF_NRA")
    p.add(*qs)
    assert p.check()==unsat
    print(name,'unsat')
# For the measured signed rectangle, a common attenuation cannot help.
reject('two ratio bands',a>=-536,a<=-526,b>=-575,b<=-563,a==b)
reject('receiver mixing',a*d-b*c!=0,
       (a*d-b*c)*e==h*d-g*c,(a*d-b*c)*f==a*g-h*b,
       (a*e+c*f-h)**2+(b*e+d*f-g)**2!=0)
# Two settings in the same arm can carry opposite unobserved path labels.
reject('visibility',a*a+b*b==1,c>=0,c<=1,(1+c*a)*(1-c*a)<0)
reject('null K, zero symmetric variation',a==0,b==0,a*c+b*d!=0)
def anomaly(Q):
    q,u,d,l,e,n=Q
    return (2*q+u+d,3*q+l,*[sum(m*x**k for m,x in zip((6,3,3,2,1,1),Q)) for k in (1,3)],2-1-1,(3+1)%2)
for N in (128,256,512,1024):
    P,R=get(4,N,0)
    C=covers(R)
    ncomp,label=connected_components(C,directed=False)
    assert ncomp>1 and (label[:,None]==label)[C].all()
    i,j=next((i,j) for i,j in zip(*np.where(R)) if (R[i]&R[:,j]).sum()==2 and not R[np.ix_(R[i]&R[:,j],R[i]&R[:,j])].any())
    x,y=np.where(R[i]&R[:,j])[0]
    assert C[i,x] and C[i,y] and C[x,j] and C[y,j]
    edges=list(zip(*np.where(C)))
    def lap(u):
        v=[0]*N
        for r,s in edges:
            v[r]+=u[r]-u[s]
            v[s]+=u[s]-u[r]
        return v
    def curv(u):
        return 2*sum((u[r]+u[s])**2 for r,s in edges)
    def altered(u):
        return [x+y for x,y in zip(u,lap(u))]
    one=[1]*N
    point=[int(t==i) for t in range(N)]
    assert altered(one)==one and curv(one)==8*len(edges)
    assert curv(point)!=curv(altered(point)) and sum(altered(point))==1
    # Unitary arm record. Complementary reads, unknown detector coherence.
    for visibility in (F(0),F(3,5),F(1)):
        pp,pm=[(1+k*visibility*F(3,5))/2 for k in (1,-1)]
        assert pp+pm==1 and min(pp,pm)>=0
    # SU(3) transport diag(z,z*,1), z=(3+4i)/5. singlet epsilon invariant.
    z,t=F(3,5),F(4,5)
    assert z*z+t*t==1 and 2*z+1==F(11,5)
    # Lift anomaly-free charges and repeat on these events, with one sterile singlet.
    for Q in [(1,-4,2,-3,6,0),(1,-2,0,-3,2,4)]:
        for families in (1,3,4):
            assert all(N*families*s==0 for s in anomaly(Q))
    # Shell clock and scaling ambiguity. No metric inference.
    X=np.rint(P*10**7).astype('int64')
    def order(Z):
        d=Z[:,0]-Z[:,0,None]
        return (d>0)&(d*d>sum((u-u[:,None])**2 for u in Z.T[1:]))
    assert np.array_equal(order(X),R) and np.array_equal(order(2*X),R)
    print(N,'Lambda components',ncomp,'lapse',curv(one),curv(point),curv(altered(point)),'clock arms',i,x,y,j,'same order x2')
