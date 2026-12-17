"""Order-only Ward dimension and two time directions."""
from itertools import combinations_with_replacement as cr, permutations
from collections import Counter,defaultdict
import numpy as np
import sympy as S
D=range(4)
pairs=list(cr(D,2))
def orbit(u,v,p):
    def move(r):
        def image(q):return tuple(sorted(r[j] for j in q))
        return (*sorted((image(u),image(v))),image(p))
    return min(map(move,permutations(D)))
classes=defaultdict(list)
for u,v in cr(pairs,2):
    for p in pairs:
        classes[orbit(u,v,p)].append((u,v,p))
rows=defaultdict(Counter)
for j,cl in enumerate(classes.values()):
    for u,v,p in cl:
        if (u+v+p).count(0)%2:rows[0,j][j]=1
        for b,(a,c) in ((u,v),(v,u)):
            for i,k in ((a,c),(c,a)):
                rows[1,b,k,tuple(sorted(p+(i,)))][j]+=1
for reflected in (0,1):
    A=S.Matrix([[row[j] for j in range(len(classes))] for key,row in rows.items() if key[0] or reflected])
    print('one flip',reflected,'monomials',sum(map(len,classes.values())),'S4 orbits',A.cols,'rank',A.rank(),'null',len(A.nullspace()))
    assert len(A.nullspace())==2-reflected
def sector(t,n,q,b):
    # De Donder gauge fixing, canonical h. Solve the full metric response.
    def fp(H,k):
        return (k@k)*((H*H).sum()-np.trace(H)**2)-2*np.sum((H@k)**2)+2*np.trace(H)*(k@H@k)
    P=np.eye(4)-np.outer(n,n)
    def form(H):
        return fp(H,q)+b*fp(P@H@P,P@q)+2*np.sum((H@q-.5*q*np.trace(H))**2)
    basis=[]
    for i,j in pairs:
        h=np.zeros((4,4));h[i,j]=h[j,i]=1
        basis.append(h)
    A=np.array([[(form(h+k)-form(h-k))/4 for h in basis] for k in basis])
    u=np.array([t@h@t for h in basis])
    H=sum(y*h for h,y in zip(basis,np.linalg.solve(A,-u)))
    assert np.max(abs(H@q-.5*q*np.trace(H)))<1e-9
    return t@H@t,2*(np.trace(H)-q@H@q)
n=np.ones(4)/2
print('t direction b, v² if real for TT, signed lapse and scalar curvature at +1 density contrast, B=q²=1')
for b in [0,-.75,-8/9,1.]:
    for t,q,label in [(n,np.array([0.,1,-1,0])/np.sqrt(2),'body'),
                       (np.eye(4)[0],np.array([0.,1,1,1])/np.sqrt(3),'chain')]:
        a,r=sector(t,n,q,b)
        # Chain case admits no real positive frequency on this TT polarization if b!=0.
        if label=='body' or b==0:
            assert abs(a+(1+b)/2)<1e-9 and abs(r-(1-b))<1e-9
            v=str(round(1+b,8))
        else:v='no_real_branch'
        print(label,b,v,'%.9g %.9g'%(a,r if abs(r)>1e-10 else 0.))
        assert (b<=-2/3)==(1+b<=1/3+1e-12)
print('lapse and curvature at B=q²=1 for signed density, chain b=0 and body b=-3/4')
for rho in [-.01,0,.01]:
    print(rho,*[rho*x for x in (-.5,1,-.125,1.75)])
