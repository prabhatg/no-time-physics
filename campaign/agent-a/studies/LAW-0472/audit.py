"""Independent direct control checks in the probability basis."""
from causal import *
from pathlib import Path
from itertools import permutations
def read(name):
    words=Path(name+'.cert').read_text().splitlines()[0].split()
    v=np.zeros(1056,dtype=int)
    for s in words[1:]:
        j,h=map(int,s.split('='))
        if j<len(v):v[j]=h
    return int(words[0]),v[:1024].reshape(8,8,4,4),v[1024:].reshape(8,4)
def wire(x,r):
    return U.index(tuple(x[i]^r[i-1]^r[i-2] for i in range(3)))
patterns=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
def termination(W,Q):
    ops=list(product(bits,repeat=4))
    indices=np.array([[[wire(tuple(f[i][2*t[i]+b[i]] for i in range(3)),t)
            for b in patterns] for t in U] for f in product(ops,repeat=3)])
    contracted=sum(W[:,:,:,b][:,indices[:,:,b],:].sum(2) for b in range(4))
    assert (contracted==8*Q[:,None,:]).all()
    print('4096 termination maps x 8 retained settings x 4 patterns. exact both ways by swap')
def prior(W,h):
    # Fixed zero references. Let each lab's outgoing pair be a fixed word
    # except for one local incoming pair. Seek mass != 1.
    for i in range(3):
        for x,y in product(range(8),repeat=2):
            for r,s in product(bits,repeat=2):
                for p,q in product(bits,repeat=2):
                    j=x^(p<<(2-i));k=y^(q<<(2-i))
                    d=sum(W[j,k,a,b]-W[x,y,a,b] for a,A in enumerate(patterns) for b,B in enumerate(patterns)
                          if A[i]==r and B[i]==s)
                    if d:
                        print('fixed references failure',i,x,y,r,s,p,q,F(int(h+d),h))
                        return
    print('no single-site failure')
def rotate(W,Q):
    out=np.zeros_like(W);v=np.zeros_like(Q)
    for j in range(3):
        ix=[U.index(t[j:]+t[:j]) for t in U]
        f=[0]+[1+(i-j)%3 for i in range(3)]
        v+=Q[np.ix_(ix,f)]
        out+=W[np.ix_(ix,ix,f,f)]
    return out,v
def static():
    V=set()
    for i,j,k in permutations(range(3)):
        for a in bits:
            for b in product(bits,repeat=2):
                for c in product(bits,repeat=4):
                    if a+max(b)+max(c)>2:continue
                    if all(a+b[u[i]]+c[2*u[i]+u[j]]<=1 for u in U):
                        V.add(tuple((i+1)*a+(j+1)*b[u[i]]+(k+1)*c[2*u[i]+u[j]] for u in U))
    return sorted(V)
if __name__=='__main__':
    h,W,Q=read('term0')
    assert (W==W.transpose(1,0,3,2)).all()
    W,Q=rotate(W,Q);h*=3
    print('cyclic average denominator',h)
    print(Q)
    assert all(Q[i,label(t)]==84 for i,t in enumerate(U) if sum(t) in (1,2))
    termination(W,Q)
    prior(W,h)
    print('largest conditional deviation',F(int(abs(W.sum(3)-Q[:,None,:]).max()),h))
    for name in ('mixlocal','mixterm','mixstrong'):
        h,_,Q=read(name)
        print(name,'depends on own setting',any(Q[j,i+1]!=Q[j^(4>>i),i+1] for i in range(3) for j in range(8)))
    V=static()
    T=np.eye(4)[np.array(V)].reshape(len(V),32)
    G=np.eye(4)[[label(t) for t in U]].ravel()
    res=linprog(np.zeros(len(V)),A_eq=T.T,b_eq=(1-G)/3)
    print('uniform-error causal source fixed process',res.success,len(V))
    if res.success:
        weights=[F(float(t)).limit_denominator(10000) for t in res.x]
        assert all(sum(weights[i] for i,r in enumerate(V) if r[t]==a)==F(int(1-G[4*t+a]),3) for t,a in product(range(8),range(4)))
        for r,w in zip(V,weights):
            if w:print(''.join(map(str,r)),w)
def adaptive():
    V=set()
    for i in range(3):
        branches=[]
        for j in range(3):
            if j==i:continue
            k=3-i-j
            branches.append([j+1]*8)
            for c in product(bits,repeat=2):
                branches.append([(k+1)*c[u[j]] for u in U])
        V.add(tuple([i+1]*8))
        for pair in product(branches,repeat=2):
            V.add(tuple(pair[u[i]][n] for n,u in enumerate(U)))
    return sorted(V)

def normal(W,h):
    # Work in the raw basis. Each lab receives two refs and two flags.
    # A constant response 00, plus single-entry changes, affinely spans
    # all 4^16 deterministic operations per lab.
    D=np.zeros((64,64,64),dtype=np.int64)
    ix=np.array([[wire(x,r) for x in U] for r in U])
    for i,r in enumerate(U):
        for j,t in enumerate(U):
            for a,A in enumerate(patterns):
                for b,B in enumerate(patterns):
                    cols=[4*(8*r[l]+4*t[l]+2*A[l]+B[l])+np.array([0,1,2,3]) for l in range(3)]
                    tile=W[ix[i,:,None],ix[j,None,:],a,b].reshape([2]*6)
                    D[np.ix_(*cols)]=tile.transpose(0,3,1,4,2,5).reshape(4,4,4)
    L=np.zeros((49,64),dtype=np.int64)
    L[:,::4]=1
    for c in range(48):
        L[c+1,4*(c//3)]=0
        L[c+1,4*(c//3)+1+c%3]=1
    for _ in range(3):D=np.tensordot(D,L.T,axes=([0],[0]))
    assert D.min()==D.max()==64*h
    print('direct normalization',D.size,'basis triples. mass',D.min(),'of',64*h)
if __name__=='__main__':
    h,W,Q=read('term0')
    W,Q=rotate(W,Q)
    normal(W,3*h)
    print('clamp counts',*[int(W[0,j][np.ix_([0,2,3],[0,2,3])].sum()) for j in (0,4)],'of',3*h)
