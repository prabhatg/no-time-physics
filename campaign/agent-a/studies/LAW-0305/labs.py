"""Gaussian observables on finite orders. Real commutator J, W=V+iJ/2."""
import numpy as np, ctypes as ct
from scipy.linalg import block_diag,eigh
from scipy.sparse import csr_matrix
from itertools import combinations
from math import sqrt,pi,log
from pathlib import Path
import sys
r=4;c=sqrt(6)/(2*pi);U=.3440434108371
unit=1/(2*pi*sqrt(6))
gain=3*(1+c*U)*unit
d=gain/2
def response(b):
    B=csr_matrix(b*unit)
    T=B
    L=np.zeros(b.shape)
    j=1
    while T.nnz:
        L+=((j==1)+c*(-1)**(j+1)*U**j/(j*r**(2*j-2)))*T.toarray()
        T=B@T;j+=1
        assert j<=len(b)+1
    return L
def state(L,name):
    J=L-L.T
    if name=='past':return d*np.eye(len(L))+L@L.T/(4*d)
    w,v=eigh(1j*J,driver='evd')
    Y=v[:,w>0]*np.sqrt(w[w>0])
    W=Y@Y.conj().T
    assert abs(W.imag*2-J).max()<1e-9
    return W.real
def symp(V,J):
    # ±nu eigenvalues of (iJ)^-1 V, nu>=1/2 before partial transpose
    a=np.linalg.eigvals(np.linalg.solve(1j*J,V))
    y=np.sort(a.real)
    assert abs(a.imag).max()<1e-7 and abs(y+y[::-1]).max()<1e-7
    return y[len(y)//2:]
def entropy(V,J):
    x=symp(V,J)-.5
    assert x.min()>-1.e-7
    return sum((z+1)*log(1+z)-z*log(z) for z in x if z>1e-12)
def info(V,J):
    h=len(J)//2
    assert abs(J[:h,h:]).max()<1.e-10
    m=entropy(V[:h,:h],J[:h,:h])+entropy(V[h:,h:],J[h:,h:])-entropy(V,J)
    pt=block_diag(J[:h,:h],-J[h:,h:])
    x=symp(V,pt)
    assert m>-1.e-7 and min(x)>0
    return np.array([m,sum(max(0,-log(2*z)) for z in x)])
def getL(R):
    H=R@R
    return response(R*(3*(H==0)-4*(H==1)))
def copies(R,a,b,k):
    # Copy the exclusive pasts. Indices of original events carried as labels.
    def past(z):return set(z)|set(np.where(R[list(z)].any(axis=0))[0])
    A=past(a);B=past(b);C=sorted(A&B);X=sorted(A-B);Y=sorted(B-A)
    assert not set(a)&B and not set(b)&A
    tags=[(i,-1) for i in C]+[(i,j) for j in range(2*k) for i in (X if j<k else Y)]
    n=len(tags)
    F=np.zeros((n,n),dtype=int)
    for l,(i,u) in enumerate(tags):
        for m,(j,v) in enumerate(tags):F[l,m]=R[i,j] if v==-1 or u==v else 0
    assert np.all((F@F>0)<=F) and np.all(np.triu(F)==0)
    for x in range(k):
        for y in range(k,2*k):
            I=[i for i,(_,t) in enumerate(tags) if t in [-1,x,y]]
            ids=[tags[i][0] for i in I]
            assert not F[I][:,list(set(range(n))-set(I))].any()
            assert np.array_equal(F[np.ix_(I,I)],R[np.ix_(ids,ids)])
    return F,[tags.index((i,0)) for i in a]+[tags.index((i,k)) for i in b]
def small():
    tally=[];samples=[]
    for n in range(1,7):
        pos=list(zip(*np.tril_indices(n,-1)));count=valid=0
        for mask in range(2**len(pos)):
            R=np.zeros((n,n),int)
            for j,(t,s) in enumerate(pos):R[t,s]=(mask>>j)&1
            if np.any((R@R>0)>R):continue
            count+=1
            chains=[(s,t) for t,s in pos if R[t,s]]
            for a,b in combinations(chains,2):
                if set(a)&set(b) or R[np.ix_(a,b)].any() or R[np.ix_(b,a)].any():continue
                ids=list(a+b);S=np.ix_(ids,ids)
                L=getL(R)
                J=(L-L.T)[S]
                if abs(J[0,1]*J[2,3])<1e-10:continue
                F,i=copies(R,a,b,2)
                T=getL(F);P=np.ix_(i,i)
                assert np.allclose((T-T.T)[P],J)
                row=[n,mask,*ids]
                for name in ['past','sj']:
                    W=state(L,name)[S];V=state(T,name)[P]
                    m,z=info(W,J)
                    e=abs(W-V).max()
                    if name=='past':assert e<1e-9 and z<1e-8
                    row.extend([m,z,e])
                valid+=1;samples.append(row)
                print('case',*['%.10g'%x for x in row])
        tally.append((n,count,valid))
    print('orders',tally)
    a=np.array(samples)
    for i in range(6,12):
        print('column',i,'max, count >1e-8','%.10g'%max(a[:,i]),(a[:,i]>1e-8).sum())
        print('witness',*['%.9g'%v for v in a[a[:,i].argmax()]])
def diamond(M,i):
    g=np.random.default_rng(305000+M+i)
    n=g.poisson(M)
    a=g.random(n)**.25
    t=(1-a)*g.choice([-1.,1.],n)
    v=g.standard_normal((n,3))
    v*=((a*g.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
    x=np.column_stack([t,v])[np.argsort(t)].copy(order='C')
    edge=np.zeros((n,n),dtype=np.uint8)
    f(n,x.ctypes.data,edge.ctypes.data)
    L=response(3*(edge==1)-4*(edge==2))
    t=x[:,0];v=x[:,1:]
    A,B=[abs(t)+np.linalg.norm(v-[s,0,0],axis=1)<.42 for s in [-.47,.47]]
    lab=np.where(A|B)[0]
    assert not L[np.ix_(A,B)].any() and not L[np.ix_(B,A)].any()
    left=np.zeros(n,bool);left[lab]=True
    for j in lab:left|=t+np.linalg.norm(v-v[j],axis=1)<t[j]
    T=L[np.ix_(left,left)]; loc=np.where((A|B)[left])[0]
    J=(L-L.T)[np.ix_(lab,lab)]
    P={}
    for name in ['sj','past']:
        V=state(L,name)[np.ix_(lab,lab)];W=state(T,name)[np.ix_(loc,loc)]
        P[name]=(V,W)
        if name=='past':assert abs(V-W).max()<1e-9
    print('raw',M,i,n,A.sum(),B.sum(),left.sum(),*['%.10g'%w for pair in P.values() for w in (abs(pair[0]-pair[1]).max(),np.mean(np.diag(pair[0])))],flush=True)
    for h in (2,4):
        if '--occupancy' in sys.argv:
            Z=np.zeros((2*h,len(lab)))
            for j,m in enumerate([A,B]):
                for k,ix in enumerate(np.array_split(np.where(m[lab])[0],h)):
                    Z[j*h+k,ix]=1
        else:
            bins=np.floor((t+.42)*h/.84)
            Z=np.array([(m&(bins==j))[lab] for m in [A,B] for j in range(h)],float)
        if min(Z.sum(1))==0:print('empty',M,i,h);continue
        Z/=np.linalg.norm(Z,axis=1)[:,None]
        K=Z@J@Z.T
        if np.linalg.svd(K,compute_uv=False).min()<1e-8:print('singular',M,i,h);continue
        for name,(v,w) in P.items():
            a,b=[info(Z@y@Z.T,K) for y in (v,w)]
            if name=='past':assert abs(a-b).max()<1e-8 and a[1]<1e-8
            print(name,M,i,h,*['%.10g'%j for j in [*a,*b]])
if __name__=='__main__':
    if sys.argv[1]=='small':small()
    else:
        lib=ct.CDLL(sys.argv[1]);f=lib.links
        f.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p];f.restype=None
        for M in [256,768]:
            for i in range(24):diamond(M,i)
