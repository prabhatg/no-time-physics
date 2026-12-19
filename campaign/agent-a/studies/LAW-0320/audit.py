"""Separate bit-string evaluator, literal elimination, and joint probability checks."""
from field import *
from itertools import product
from fractions import Fraction as F
from scipy.stats import sem

def independent(a,m,q):
    n=len(a)+1
    states=[t[::-1] for t in product((0,1),repeat=n) if sum(t)==n//2]
    idx={t:j for j,t in enumerate(states)}
    G=np.zeros((len(idx),len(idx)))
    p=[0]+list(a)+[0]
    for t,j in idx.items():
        electric=0
        for i,u in enumerate(t):
            stagger=1-2*(i%2)
            G[j,j]+=stagger*m*(u-i%2)
            electric+=u-i%2
            if i==n-1:break
            G[j,j]+=.5*a[i]*(electric+q-stagger/4)**2
            if u!=t[i+1]:
                k=idx[t[:i]+(t[i+1],u)+t[i+2:]]
                G[j,k]=-1/np.sqrt((p[i]+p[i+1])*(p[i+1]+p[i+2]))
        assert electric==0
    return G,np.array(states)
def remove(G,drop):
    keep=~drop
    A=G[keep][:,keep]
    B=G[keep][:,drop]
    W=G[drop][:,drop]
    return A-B@np.linalg.solve(W,B.T)
def literal(a,m):
    # Inserted sites 3..6 project onto their sea values. Two disjoint pairs.
    G,t=independent(a,m,.13)
    H,X,d=make(a,m)
    assert np.linalg.norm(G-H-np.diag(.13*d+.13**2*sum(a)/2))<1e-10
    E,V=np.linalg.eigh(G)
    p=(t[:,3]!=1)|(t[:,4]!=0);r=(t[:,5]!=1)|(t[:,6]!=0)
    keep=~(p|r)
    assert keep.sum()==20
    out=[]
    for i in (0,1):
        W=G-E[i]*np.eye(len(t))
        S=remove(W,p|r)
        for u,v in [(p,r),(r,p)]:
            assert np.linalg.norm(S-remove(remove(W,u),v[~u]))<1e-7
        z=V[keep,i]
        assert np.linalg.norm(S@z)<1e-9
        lift=np.linalg.solve(W[~keep][:,~keep],-W[~keep][:,keep]@z)
        assert max(abs(lift-V[~keep,i]))<1e-8
        out.extend([z@z,np.linalg.norm(S@z)])
        if i==0:A=S+np.eye(20)*E[0]
        else:out.append(np.linalg.norm(A-S-np.eye(20)*E[1],2))
    return out

def joint(a,m):
    H,X,d=make(a,m)
    e,v=eigh(H,driver='evd')
    B=v@subspace(e,project(v,d),20,4)
    assert np.linalg.norm(B.T@B-np.eye(24))<1e-10
    P=B@B.T
    diag=P.diagonal()
    exit_prob=v[:,0]**2@(1-diag)
    assert exit_prob>0
    E,V,g,f=target(H,d,.13,sum(a))
    b,r=eigh(B.T@(H+np.diag(.13*d))@B,driver='evd')
    z=r[:,0]
    joint=np.zeros((2,2))
    ref=np.zeros_like(joint)
    endpoints=[(X[:,i]>0).astype(int) for i in [0,-1]]
    assert all(len(set(x))==2 for x in endpoints)
    for i,j in product(range(2),repeat=2):
        x=B[(endpoints[0]==i)&(endpoints[1]==j)]
        joint[i,j]=z@(x.T@x)@z
        ref[i,j]=np.sum(V[(endpoints[0]==i)&(endpoints[1]==j),0]**2)
    # Exact joint versus product of projected binary marginals.
    A,C=[project(B,x) for x in endpoints]
    assert abs(joint.sum()-1)<1e-9 and abs(joint[1].sum()-z@A@z)<1e-9
    return [exit_prob,.5*np.abs(joint-ref).sum(),abs(z@A@C@z-joint[1,1]),np.linalg.norm(A@C-project(B,endpoints[0]*endpoints[1]),2)]
def show(name,v):
    print(name,'mean SE max',*('%.8g'%j for x in np.array(v).T for j in (x.mean(),sem(x),x.max())))
rows=[]
for b,j,M,ac,_ in labs():
    for m in [.02,1]:
        for n in (8,10):
            a=split(ac[:-1],n)
            obs=joint(a,m)
            check=literal(a,m) if n==10 else [-1]*5
            rows.append([b,j,m,n,*obs,*check])
save('audit.dat',rows)
a=np.array(rows)
for n,m in product((8,10),(.02,1)):
    t=a[(a[:,0]>0)&(a[:,2]==m)&(a[:,3]==n)]
    show('joint '+str((n,m)),t[:,4:8])
    if n==10:show('literal '+str(m),t[:,[8,10,12]])
# Equal moments, unequal dynamics. Exact pi phases on integer gaps.
for vals in [(1,0,54,0,25),(0,16,0,64,0)]:
    def moment(k,odd=False):
        return sum(F(x,80)*F(i)**k for i,x in enumerate(vals,1) if i%2 or not odd)
    ms=[moment(k) for k in range(-2,2)]
    assert ms==[F(1,10),F(3,10),1,F(18,5)]
    print('rival',*ms,'leakage field',4*moment(-2,True),4*moment(-1,True))
