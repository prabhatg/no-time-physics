"""Direct spin circuit vs classical conditional record and Weyl histories."""
import numpy as np
from scipy.linalg import expm
from itertools import combinations,product
from functools import reduce
from flint import arb,ctx
ctx.prec=160
def log(*xs):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in xs))
def ck(x,y,eps=1e-9):
    assert np.max(np.abs(np.asarray(x)-y))<eps
def orders(n):
    p=list(combinations(range(n),2))
    for bits in product([0,1],repeat=len(p)):
        C=np.zeros((n,n))
        for (i,j),v in zip(p,bits):C[j,i]=v
        if np.all((C@C==0)|(C==1)): yield C
def extend(C):
    out=[];todo=set(range(len(C)))
    while todo:
        i=max(i for i in todo if not any(C[i,j] for j in todo))
        out.append(i);todo.remove(i)
    return out
def records(C,h):
    z=np.array(list(product([1.,-1.],repeat=len(C))))
    f=h+z@C.T/2
    p=((1-z*np.sin(f))/2).prod(axis=1)
    ck(p.sum(),1.)
    return p,p@f
def influence(K,V,x,y):
    d=x-y
    return np.exp(1j*d@K@((x+y)/2)-d@V@d/2)
def main():
    # X and Z in local tensor factors. |−Y> prepares [Z,X] mean −2i.
    X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
    for n in range(1,5):
        I=np.eye(n);A=np.eye(2**n)
        def basis(m):return np.array([reduce(np.kron,[m if i==j else np.eye(2) for i in range(n)]) for j in range(n)])
        u,v=basis(X),basis(Z)
        psi=reduce(np.kron,[np.array([1,-1j])/np.sqrt(2)]*n)
        total=0
        for idx,C in enumerate(orders(n)):
            total+=1;K=C/2;J=K-K.T
            V=(I+C@C.T)/4
            phi=(u+np.einsum('ij,jab->iab',C,v))/2
            vectors=phi@psi
            ck(vectors.conj()@vectors.T,V-1j*J/2)
            def unit(h,feedback,schedule):
                s=psi.copy();e=np.zeros(n)
                for i in schedule:
                    y=h[i]*A+phi[i]
                    e[i]=np.vdot(s,y@s).real
                    s=expm(-1j*(y@y/2 if feedback else h[i]*phi[i]))@s
                return s,e
            h=np.sin(np.arange(n)+idx+.2)
            for fb in [False,True]:
                s,e=unit(h,fb,range(n))
                a,b=unit(h,fb,extend(C))
                ck(s,a);ck(e,b)
                if fb:
                    p,mean=records(C,h)
                    ck(abs(s)**2,p);ck(e,mean)
                    log('response n id mask mean spin Gaussian',n,idx,''.join(str(int(x)) for x in C.ravel()),*e,*np.linalg.solve(I+K,h))
                else:ck(e-h,-K@np.sin(h))
            paths=np.array([h,np.cos(h),h*0,h/3,-h,h+1])
            S=np.array([unit(x,False,range(n))[0] for x in paths])
            for gram in (S@S.conj().T,np.array([[influence(K,V,x,y) for y in paths] for x in paths])):
                ck(gram.diagonal(),1)
                assert np.linalg.eigvalsh(gram).min()>-1e-9
            # Compare to an independent multiplication of elementary Weyl factors.
            for x,y in zip(paths,paths[::-1]):
                w=np.zeros(n);ph=0
                for i,c in list(enumerate(-y))+list(enumerate(x))[::-1]:
                    ph+=c*(w@J[:,i])/2;w[i]+=c
                ck(np.exp(1j*ph-w@V@w/2),influence(K,V,x,y))
                a=x.copy();b=y.copy();a[-1]=b[-1]=0
                p0=influence(K,V,a,b)
                def spin(a,b):
                    return np.vdot(unit(b,False,range(n))[0],unit(a,False,range(n))[0])
                q0=spin(a,b)
                a[-1]=b[-1]=.79
                ck(influence(K,V,a,b),p0);ck(spin(a,b),q0)
        log('orders',n,total)
    # Full phase of spin circuit disappears from diagonal Z statistics.
    s=arb(1)/2
    for k in [0,1,2,4,8,12,32,64]:
        a=-s*s.cos()**k
        if k<=12:
            N=k+2;C=np.tril(np.ones((N,N)),-1);C[:k,:k]=0
            h=np.zeros(N);h[k]=1e-5
            val=(records(C,h)[1][-1]-records(C,-h)[1][-1])/2e-5
            ck(val,float(a),1e-7)
        log('parents spin gaussian',k,a.str(13),-.5)
    C=np.tril(np.ones((3,3)),-1);h=np.array([1e-5,0,0])
    r=(records(C,h)[1]-records(C,-h)[1])/2e-5
    a=-(1-s.sin())/2
    ck(r[-1],float(a),1e-7);assert a<-arb(1)/4
    log('chain linear spin vs quantum Gaussian',a.str(13),-.25)
    # Shared diagonal 0→2 of triangles 012 and 023.
    B=np.array([[-1,1,0,0],[0,-1,1,0],[-1,0,1,0],[0,0,-1,1],[-1,0,0,1]])
    D=np.array([[1,1,-1,0,0],[0,0,1,1,-1]])
    K=np.array([[0.,0],[.5,0.]])
    ck(D@B,0);assert np.linalg.matrix_rank(D)==2
    G=D.T@K@D;ck(B.T@G,0);ck(G@B,0)
    assert np.linalg.norm(G)>0
    log('gain shared edge diagonal',G[2,2])
    for d in [1.,1.5,3.]:
        h=np.array([1,-1.]);E=h/(1-d/2)
        ck(np.array([1.,-1.])@((np.eye(2)+2*d*K)@E-h),0)
        log('opposite faces gain',d,E[0])
if __name__=='__main__':main()
