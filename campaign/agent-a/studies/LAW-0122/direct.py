"""Full comparator, tag and rotor dynamics without removing the crossing operators."""
from lead import *
from scipy.sparse import kron,eye,csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
# Reuse LAW-0121's convention for the energy-preserving completion.
def station():
    U=np.zeros((16,16))
    for n,x,l in product(range(4),range(2),range(2)):
        q=n+x
        y=l if 0<q<4 else x
        sign=x if 0<q<4 else (x^l)
        for r in [0,1]:U[4*(q-y)+2*y+r,4*n+2*x+l]=(-1)**(sign*r)/sqrt(2)
    check(U.T@U,np.eye(16))
    charge=[n+b for n,b in product(range(4),range(2)) for _ in [0,1]]
    check(np.diag(charge)@U,U@np.diag(charge))
    return U

def device(tags):
    n=len(tags);H,k,X=graph(n)
    I=eye(16);U=csr_matrix(station())
    A=kron(kron(U,I),eye(2),format='csr')
    B=kron(kron(I,U),eye(2),format='csr')
    idx=np.arange(512);latch=(idx//2)%2
    flip=csr_matrix((np.ones(512),(idx^latch,idx)),shape=(512,512))
    x=np.zeros(512,complex)
    for j,b in product(range(4),[0,1]):
        x[((4*j+2*(1-b))*16+4*(3-j)+2*b)*2]=sin(pi*(j+1)/5)/sqrt(5)
    check(x@x,1)
    dH=k[:,None]-k
    T=kron(csr_matrix(H*(dH==0)),eye(512),format='csr')
    for i,tag in enumerate(tags):
        hop=csr_matrix(H*(dH==1)*(k==i))
        gate=diags(float(tag)**((idx//4)%2))
        if i==0:gate=gate@A
        if i==n-1:gate=flip@B@gate
        edge=kron(hop,gate,format='csr')
        T+=edge+edge.T
    return H,k,T,x,(-1.)**((idx//32)%2),(-1.)**latch,(-1.)**(idx%2)
def test():
    rows=[]
    for tags in [(1,1),(1,-1),(-1,1,1),(1,-1,-1)]:
        n=len(tags);H,k,T,x,A,B,L=device(tags)
        psi=np.kron(np.eye(len(k))[0],x)
        t=2.5
        def walk(T,v):return expm_multiply(-1j*t*T,v)
        p=abs(walk(T,psi).reshape(-1,512))**2
        ref=abs(expm(-1j*t*H)[:,0])**2
        err=check(p.sum(axis=1),ref)
        C=np.prod(tags)*cos(pi/5)
        q=p[-1]/ref[-1];check(q@(L-B)**2)
        check(q@A);check(q@B);check(q@(A*B),C)
        # Exploratory conditioned no-click audit. Hard gate until issue.
        cut=np.repeat(k<=1,512)
        pre=T[cut][:,cut];k1=k[k<=1]
        g=1.
        y=walk(pre-.5j*diags(np.repeat(k1,512).astype(float)),psi[cut])
        out=[]
        for a in [-1,1]:
            v=psi*0;v[cut]=y*np.kron(k1,A==a)
            z=walk(T-.5j*diags(np.repeat((k==0)|(k==n),512).astype(float)),v)
            last=abs(z[-512:])**2
            assert last.sum()>1e-8
            check(last@B/last.sum(),C*a)
            check(last@(A-a)**2)
            out.append([np.vdot(v,v).real,last.sum(),abs(z[:512])@abs(z[:512])])
        check(out[0],out[1])
        if rows and rows[-1]['n']==n:check(out[0],rows[-1]['hazards'])
        rows.append(dict(n=n,tags=str(tags),dimension=len(psi),snapshot=ref[-1],
            contrast=q@(A*B),error=err,hazards=out[0]))
    write('direct',rows);print(*rows,sep='\n')
if __name__=='__main__':test()
