"""Direct full station-register check, entropy audit and exploratory limiting rival."""
from collision import *
from scipy.sparse import kron, eye, csr_matrix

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

def explicit(chi,phis,lam):
    # A and B gates in the stored (ladder, occupation, latch) basis.
    I=eye(16,format='csr');S=csr_matrix(station())
    A=kron(S,I,format='csr');B=kron(I,S,format='csr')
    ident=eye(256,format='csr');gate=[ident,A,A,A,B@A]
    psi=np.zeros(256,complex)
    for n,b in product(range(4),[0,1]):
        idx=(4*n+2*(1-b))*16+4*(3-n)+2*b
        psi[idx]=sqrt(2/5)*sin(pi*(n+1)/5)*sqrt(lam if not b else 1-lam)
    x=np.arange(256);branch=(x//2)%2
    signA=(-1.)**(x//16);signB=(-1.)**x
    kraus={}
    for j in range(4):
        for k in range(max(0,j-1),j+2):
            mats=blocks(4,.36,chi,phis,j,k)
            parts=[]
            for a,i in product(range(3),repeat=2):
                factor=np.array([m[a,i] for m in mats])[branch]*sqrt([.6,.2,.2][i])
                if np.any(abs(factor)>1e-13):
                    # On all interior nonzero retained transitions A commutes
                    # with the diagonal B branch operator.
                    K=gate[k]@ident.multiply(factor)@gate[j].getH()
                    parts.append(K.tocsr())
            kraus[j,k]=parts
    # Keep only nonterminal sectors and the separately accumulated scored output.
    rho={0:np.outer(psi,psi.conj())};final=np.zeros(256)
    for step in range(32):
        nxt={}
        for j,y in rho.items():
            for k in range(max(1,j-1),j+2):
                for K in kraus[j,k]:
                    a=(K.conj()@(K@y).T).T
                    if j==0:a[signA[:,None]!=signA[None,:]]=0 # retain a classical sign
                    if k==4:final+=a.diagonal().real
                    else:nxt[k]=nxt.get(k,0)+a
        rho=nxt
    return final.sum(),final@(signA*signB)

def entropy(a):
    vals=np.linalg.eigvalsh(a)
    assert min(vals)>-1e-11
    return -sum(x*log(x) for x in vals if x>1e-13)
def audit():
    rows=[]
    for chi,angles,lam in [(.6,(0.,0.),.5),(.6,(pi,pi),.8),(.6,(pi/2,-pi/2),.5),
                           (1.,(pi/2,pi/2),.5),(1.,(pi/2,-pi/2),.5)]:
        P,K=explicit(chi,angles,lam)
        end=direct(4,.36,chi,angles,gibbs(1/3),32)[-1]
        error=check([P,K],[end['success'],scored(end,lam)])
        rows.append(dict(chi=chi,phi0=angles[0],phi1=angles[1],lam=lam,success=P,
            correct=(P+K)/2,accuracy=(1+K/P)/2,error=error))
    for b in [0,1]:
        for j in range(4):
            for k in range(max(0,j-1),j+2):
                X,Y=[blocks(4,.36,1.,ph,j,k)[b] for ph in [(pi/2,pi/2),(pi/2,-pi/2)]]
                check(abs(X)**2,abs(Y)**2)
                check(X@gibbs(1/3)@X.conj().T,Y@gibbs(1/3)@Y.conj().T)
    write('audit',rows);print(*rows,sep='\n')
    out=[]
    for R in [1/3,.5,1.]:
        tau=gibbs(R);beta=-log(R)/6
        for s in [0,1,3,4]:
            unitary=scattering(4,.36,.6,0.,0)
            M=np.diag(np.eye(5)[s])
            final=unitary@np.kron(M,tau)@unitary.conj().T
            joint=final.reshape(5,3,5,3)
            program=np.trace(joint,axis1=1,axis2=3);cell=np.trace(joint,axis1=0,axis2=2)
            Q=6*(tau[0,0]-cell[0,0].real)
            check(Q,6*(np.arange(5)@program.diagonal().real-s))
            mutual=entropy(program)+entropy(cell)-entropy(final)
            relative=-entropy(cell)-cell.diagonal().real@np.log(tau.diagonal())
            check(entropy(program)+beta*Q,mutual+relative)
            out.append(dict(R=R,j=s,netEnergy=Q,initialEntropy=entropy(tau),cellEntropy=entropy(cell),
                programEntropy=entropy(program),mutual=mutual,relative=relative))
    write('entropy',out)
if __name__=='__main__':audit()
