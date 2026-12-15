"""Additional state, without identifying it with a determinant."""
import numpy as np,csv
from layers import get,volume,intervals,phase,smeared,solve_triangular
from scipy.linalg import norm
def work(n,r):
    P,R=get(4,n,r)
    h=intervals(R)
    L=R&(h==0)
    e=n**(-1/3)
    a=4*np.sqrt(e*n/volume(4)/6)
    F=R*smeared(4,e,n)[h]*(a/(a+1))
    I=np.eye(n)
    def inv(D):
        return solve_triangular(D,I,unit_diagonal=True,check_finite=False)
    D=I-F
    G=inv(D)
    val,V=np.linalg.eigh(1j*(G-G.T))
    W=(V*np.maximum(val,0))@V.conj().T
    N=D.T@W@D
    def err(A,B):
        return norm(A-B)/norm(B)
    check=err(N-N.conj(),1j*(D.T-D))
    g=np.exp(1j*1.7*np.sin(np.arange(n)))
    rot=g[:,None].conj()*g
    T=inv(D*rot)
    miss=err(T.conj().T@N@T,W*rot)
    assert miss>.01
    c=1+np.max(np.sum(abs(F)+abs(F.T),axis=1))/2
    ct=inv(I-L)
    def load(U):
        D=I-F*(inv(I-L*U)/np.maximum(1,ct))
        G=inv(D)
        K=1j*(D.conj().T-D)/2
        assert c-np.max(abs(K).sum(1))>.9999999
        def push(J):
            return G.conj().T@J@G
        def pair(plus,minus):
            return 2*(plus*minus.T).imag
        A,B=push(c*I+K),push(c*I-K)
        H=pair(A,B)
        dbl=pair(push(2*c*I+K),push(2*c*I-K))
        return A,B,H,err(A-B,1j*(G-G.conj().T)),err(dbl,2*H)
    u=np.exp(1j*phase(P))
    A,B,H,x,y=load(u)
    Ar,Br,Hr,v,w=load(u*rot)
    worst=max(check,x,y,v,w,err(Ar,A*rot),err(Br,B*rot),err(Hr,H))
    assert worst<1e-8
    return n,r,c,miss,norm(H[R]),worst
with open('noise.csv','w') as fd:
    emit=csv.writer(fd,lineterminator='\n')
    emit.writerow('N rep c wardMiss bubbleNorm maxError'.split())
    for n in (128,256,512):
        data=np.array([work(n,r) for r in range(12)])
        for x in data:emit.writerow(['%.11g'%v for v in x])
        print(n,'min fixed miss %.7g max fixed miss %.7g max completed error %.6g'%(
            data[:,3].min(),data[:,3].max(),data[:,5].max()),flush=True)
