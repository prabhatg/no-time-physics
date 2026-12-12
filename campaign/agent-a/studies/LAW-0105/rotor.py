"""Dressed SU(2) link operators, in floating point or a split finite field."""
import numpy as np
from itertools import product,combinations

def build(L,K,p=0,mode='free',tilt=1):
    assert K<=2
    dtype=np.int64 if p else float
    sq={0:0,1:1}
    for i in (2,3,-1):
        if p:sq[i]=next(t for t in range(p) if (t*t-i)%p==0)
        else:sq[i]=np.sqrt(i) if i>0 else 1j
    def div(a,b):return (a*pow(int(b),-1,p))%p if p else a/b
    def mod(a):return a%p if p else a
    def mul(a,b):return mod(a*b)
    basis=[(n,a,b) for n in range(K+1) for a,b in product(range(n+1),repeat=2)]
    d=len(basis)
    def mat():return np.zeros((d,d),dtype)
    Zl,Zr,Pl,Pr,C=[mat() for _ in range(5)]
    U={(i,j):mat() for i,j in product(range(2),repeat=2)}
    for h,(n,a,b) in enumerate(basis):
        C[h,h]=n*(n+2)
        Zl[h,h]=n-2*a
        Zr[h,h]=2*b-n
        if a:Pl[basis.index((n,a-1,b)),h]=-sq[a]*sq[n+1-a]
        if b<n:Pr[basis.index((n,a,b+1)),h]=sq[n-b]*sq[b+1]
        if n==K:continue
        for i,j in U:
            v=basis.index((n+1,a+i,b+j))
            w=div(sq[a+1 if i else n+1-a]*sq[b+1 if j else n+1-b],sq[n+1]*sq[n+2])
            U[i,j][v,h]=w
            U[1-i,1-j][h,v]=(-1)**(i+j)*w
    O={'z0':Zl,'p0':Pl,'m0':Pl.T,'z1':Zr,'p1':Pr,'m1':Pr.T,
       'C':C,'T':U[0,0]+U[1,1],'F':U[1,0]-U[0,1],'G':sq[-1]*(U[0,0]-U[1,1]),
       'Z':np.diag([1,-1]).astype(dtype),'X':np.array([[0,1],[1,0]],dtype)}
    for i,j in U:
        O['u%d%d'%(i,j)]=U[i,j]
        O['v%d%d'%(i,j)]=U[j,i].T
    O={k:mod(M) for k,M in O.items()}
    # Rungs go down, horizontals go right. Each term is a list of tensor monomials.
    ends=[(2*i,2*i+1) for i in range(L+1)]+[(2*i+r,2*i+r+2) for r in range(2) for i in range(L)]
    E=len(ends)
    dims=[d]*E+[2]*4
    terms=[]
    def add(name,w,x,ops,kind):
        # x = twice column. N lives at the cell center or vertex.
        weight=div(w*(20*L+tilt*x),20*L*1000)
        terms.append((name,weight,x,ops,kind))
    for e,(a,b) in enumerate(ends):
        x=a//2+b//2
        add('electric%d'%e,31+e%7,x,[(1,{e:'C'})],'field')
        add('hop%d'%e,-(243+e*11),x,[(1,{e:'T'})],'matter')
    for v in range(2*L+2):
        star=[(i,t.index(v)) for i,t in enumerate(ends) if v in t]
        w=22+v%5
        for i,_ in star:add('mass%d_%d'%(v,i),w,2*(v//2),[(1,{i:'C'})],'matter')
        for (i,a),(j,b) in combinations(star,2):
            ops=[(f,{i:u+str(a),j:t+str(b)}) for f,u,t in [(2,'z','z'),(4,'p','m'),(4,'m','p')]]
            add('pair%d_%d_%d'%(v,i,j),w,2*(v//2),ops,'pair')
    for x in range(L):
        ops=[(1,{L+1+x:'u%d%d'%(a,b),x+1:'u%d%d'%(b,c),2*L+1+x:'v%d%d'%(c,h),x:'v%d%d'%(h,a)})
             for a,b,c,h in product(range(2),repeat=4)]
        add('loop%d'%x,-171-7*x,2*x+1,ops,'loop')
    for k,x in enumerate([0,L,0,L]):
        name='ABCD'[k]
        for a,w in [('X',[410,580,330,510]),('Z',[180,270,160,140])]:
            add(name+a,w[k],2*x,[(1,{E+k:a})],'spin')
        u=['T','T','F','G'][k] if mode=='pins' else 'T'
        add(name+'link',0 if mode=='cut' and k==1 else [261,307,224,273][k],2*x,[(1,{E+k:'Z',x:u})],'contact')
    return dims,O,terms
