"""Independent density calculation on both ladders, both signal modes and four output bits.
Full fixed-charge subspace, energy-conserving rotations and explicit bit permutations."""
import itertools as it, numpy as np, scipy.linalg as la
import json
from scipy.sparse import csr_matrix,eye,kron
def labels(n):
    return [x for x in it.product(range(n+2),range(n+2),range(2),range(2)) if sum(x)==n+1]
def splitter(L,which):
    # Generate a rotation from the skew exchange, then account for the input reflection.
    T=np.zeros((len(L),len(L)))
    sign=np.ones(len(L))
    for i,(k,m,a,b) in enumerate(L):
        if which=='source' and a!=b:
            if b:sign[i]=-1
            else:T[L.index((k,m,0,1)),i]=1
        if which=='left':
            if a: sign[i]=-1
            elif k>0:T[L.index((k-1,m,1,b)),i]=1
        if which=='right':
            if b: sign[i]=-1
            elif m>0:T[L.index((k,m-1,a,1)),i]=1
        if which=='prepare' and m:
            T[L.index((k+1,m-1,a,b)),i]=np.sqrt((k+1)*m)
    R=la.expm(np.pi*(T-T.T)/4)
    return R@np.diag(sign)
def make(n,s):
    L=labels(n)
    z=np.eye(len(L))[L.index((0,n,1,0))]
    z=splitter(L,'prepare')@z
    A,B,C=[splitter(L,w) for w in ('left','right','source')]
    sgn=np.diag([s**b for k,m,a,b in L])
    U=sgn@A@B@sgn@C
    assert np.allclose(U.T@U,np.eye(len(L)))
    return L,z,U
def entropy(rho):
    eig=la.eigvalsh((rho+rho.T.conj())/2,check_finite=False)
    assert min(eig)>-1e-9 and abs(sum(eig)-1)<1e-8
    w=eig[eig>1e-13]
    return -float(w@np.log(w))
gibbs=np.diag([15,1])/16
pair=np.kron(gibbs,gibbs)
def cycle(n,s,mode):
    L,z,U=make(n,s);d=len(z)
    rho=np.kron(np.outer(z,z),np.kron(pair,pair))
    gate=kron(csr_matrix(U),eye(16),format='csr')
    perm=[]
    for l,(k,m,a,b) in enumerate(L):
        for f,h,c,e in it.product(range(2),repeat=4):
            perm.append(l*16+8*c+4*e+2*(a^f)+(b^h))
    inv=np.argsort(perm)
    out=[];work=0
    log15=np.log(15)
    sample=[]
    for j in range(1,33):
        before=rho.diagonal().reshape(-1,4).sum(axis=0)
        tmp=gate@rho
        rho=(gate@tmp.T).T[np.ix_(inv,inv)]
        Z=rho.reshape(d,4,4,d,4,4)
        after=rho.diagonal().reshape(-1,4).sum(axis=0)
        work+=log15*((after-before)@[0,1,1,2])
        # D is measured only on logged trials or at a terminal diagnostic.
        exported=np.einsum('iab iac->bc',Z)
        if mode=='logged':
            Z*=np.eye(4).reshape(1,1,4,1,1,4)
        if mode=='fresh':
            reduced=np.trace(Z,axis1=2,axis2=5).reshape(4*d,4*d)
            rho=np.kron(reduced,pair)
        full=rho.reshape(d,16,d,16)
        system=np.trace(full,axis1=1,axis2=3)
        mem=np.trace(full,axis1=0,axis2=2)
        probs=system.diagonal()
        freq=np.zeros(4)
        impulse=charge=kin=0.
        for weight,(k,m,a,b) in zip(probs,L):
            freq[a*2+b]+=weight
            impulse+=weight*(b-a)
            charge+=weight*(k+m)
            kin+=weight*.75*(a/5+b/7)
        token=np.zeros(((n+2)**2,)*2)
        for u,(k,m,a,b) in enumerate(L):
            for v,(l,r,x,y) in enumerate(L):
                if a==x and b==y:token[k*(n+2)+m,l*(n+2)+r]+=system[u,v]
        total=entropy(rho);sys=entropy(system);memory=entropy(mem)
        info=sys+memory-total
        assert info>-1e-8
        row=[*freq,freq@[1,-1,-1,1],after@[1,-1,-1,1],after@[0,1,1,2],impulse,charge,work]
        out.append(row+[total,sys,entropy(token),entropy(exported),memory,info,kin])
        if j in [1,2,8,32]:
            sample.append(dict(passNumber=j,active=[list(x) for x in L],system=system.tolist(),D=exported.tolist()))
    return out,sample
def tidy(x):
    if isinstance(x,list):return [tidy(v) for v in x]
    if isinstance(x,dict):return {k:tidy(v) for k,v in x.items()}
    return round(float(x),11) if isinstance(x,(np.floating,float)) else x
if __name__=='__main__':
    data=[];reduced=[]
    for n in [0,1,3,7]:
        sets=[]
        for s in (1,-1):
            models=[]
            for m in ('closed','logged','fresh'):
                a,b=cycle(n,s,m)
                models.append(a)
                if n==3 and s==1:reduced.append(b)
            sets.append(models)
        data.append(sets)
    for name,x in [('observed',data),('reduced',reduced)]:
        open(name+'.json','w').write(json.dumps(tidy(x),separators=(',',':')))
