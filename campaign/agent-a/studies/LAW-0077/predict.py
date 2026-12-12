"""Forecast from disjoint rational stars. No evaluator import or data access."""
from fractions import Fraction as R
import sys
import numpy as np

prime=1000003
def mod(x):
    return x.numerator*pow(x.denominator,-1,prime)%prime

def star(c,pitch):
    # K[0,i]=c[i-1]. K^3 = -||c||² K
    n=len(c)+1
    K=np.full((n,n),R(0),dtype=object)
    K[0,1:]=c
    K[1:,0]=-K[0,1:]
    I=np.eye(n,dtype=int)
    Q=I+(pitch*K+pitch**2*(K@K)/2)/(1+pitch**2*sum(x*x for x in c)/4)
    assert np.array_equal(Q.T@Q,I)
    assert np.array_equal((2*I-pitch*K)@Q,2*I+pitch*K)
    return K,Q

def lattice(nx,ny,h,den):
    edges=[(x,y,a) for a in range(2) for y in range(ny+1-a)
           for x in range(nx+a)]
    faces=[(x,y) for y in range(ny) for x in range(nx)]
    m,n=len(edges),len(faces)
    size=3*m+n
    D=np.zeros(((nx+1)*(ny+1),m),int)
    weights=[]
    for k,(x,y,a) in enumerate(edges):
        tail=y*(nx+1)+x
        D[tail,k]=1
        D[tail+(nx+1 if a else 1),k]=-1
        weights.append([(R(1),R(1)),(R(1,2),R(3,2)),
                        (R(2+k%3,4),R(4+(2*k+1)%5,4))][h])
    G=np.full((D.shape[0],size),R(0),dtype=object)
    G[:,:m]=D
    G[:,m+n:2*m+n]=D*np.array([g/v for g,v in weights],object)
    layers=[[],[],[]]
    for k,(g,v) in enumerate(weights):
        layers[0].append(([2*m+n+k,k,m+n+k],[g,-v]))
    for b,(x,y) in enumerate(faces):
        cycle=[(x,y,0),(x+1,y,1),(x,y+1,0),(x,y,1)]
        layers[1+(x+y)%2].append(([m+b]+[edges.index(e) for e in cycle],
                                  list(map(R,[-1,-1,1,1]))))
    A=np.zeros((size,size))
    S=np.eye(size)
    Am=np.zeros_like(A,dtype=np.int64)
    Sm=np.eye(size,dtype=np.int64)
    for step,l in enumerate([0,1,2,1,0]):
        seen=set()
        for ids,c in layers[l]:
            assert seen.isdisjoint(ids)
            seen.update(ids)
            K,Q=star(c,R(1,den if l==2 else 2*den))
            assert not (G[:,ids]@K).any()
            assert np.array_equal(G[:,ids]@Q,G[:,ids])
            if step<3:
                A[np.ix_(ids,ids)]+=K.astype(float)
                Am[np.ix_(ids,ids)]+=np.vectorize(mod)(K)
            S[ids]=Q.astype(float)@S[ids]
            Sm[ids]=(np.vectorize(mod)(Q)@Sm[ids])%prime
    M=(Sm@Am-Am@Sm)%prime
    i,j=np.unravel_index(np.argmax(M),M.shape)
    return A,S,G.astype(float),D,m,n,np.array([i,j,M[i,j]])

def forecast(nx,ny,h,den):
    A,S,G,D,m,n,witness=lattice(nx,ny,h,den)
    N=len(S)
    F=(S-S.T)*den/2
    eig,V=np.linalg.eigh(1j*F)
    active=abs(eig)>1e-9
    U=V[:,active]
    f=abs(eig[active])
    O=((U*f)@U.conj().T).real
    Y=((U/f)@U.conj().T).real
    H=(U@U.conj().T).real
    # Ground Wightman factor per signed spectral subspace
    L=V[:,eig < -1e-9]
    d=-eig[eig < -1e-9]
    def leak(M):
        W=(L*d+1j*M@L)/(2*np.sqrt(d))
        return W@W.conj().T
    leakA,leakF=leak(A),leak(F)
    a=np.eye(N)
    checks=[G@S-G,S.T@S-a,S@O-O@S,S@Y-Y@S,G@H,H@A-A,
            (H@A+A@H)/2-A, O@Y-H, G@A, S@H-H@S,
            leakA-(A-F)@(L/d)@L.conj().T@(A-F).T/4]
    report=dict(A=A,D=D,witness=witness,defect=np.linalg.norm(S@A-A@S,2),
                nullity=N-len(f),gap=f.min(),cosmin=np.linalg.eigvalsh((S+S.T)/2).min(),
                residual=max(np.linalg.norm(a) for a in checks),bracket=np.linalg.norm(F-A,2),
                leak=leakA.trace().real,local=leakA.diagonal().real.max(),
                rival=leakF.trace().real,forbidden=leakA)
    for r,count in enumerate((0,den//2,den,2*den)):
        T=np.linalg.matrix_power(S,count)
        X=T[:,2*m+n]
        report.update({f'x{r}':X,f'q{r}':-G[:,m+n:2*m+n]@X[m+n:2*m+n],
                       f'c{r}':(T@O+A@T@Y@A.T)/4,f'k{r}':(T@A+A@T)/2})
    report['fraction']=report['leak']/np.trace(report['c0'])
    return report

if __name__=='__main__':
    out={}
    for den in [64,128]:
        for x,y in [(2,2),(3,2),(3,3),(4,3)]:
            for h in range(3):
                for k,v in forecast(x,y,h,den).items():
                    out[f'{x}{y}{h}_{den}_{k}']=v
    A,S,G,D,m,n,_=lattice(8,2,0,64)
    out['cone']=S[[7,m+7],2*m+n]
    # Reverse only E' on a normalized matter star, j=1 initially.
    bad=np.array([[0.,1.,-1.],[1.,0.,0.],[1.,0.,0.]])
    I=np.eye(3)
    u=np.linalg.solve(128*I-bad,(128*I+bad)[:,0])
    out['bad']=np.array([u[1]+u[2],u@u-1])
    np.savez_compressed(sys.argv[1],**out)
