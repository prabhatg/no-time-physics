from graphs import *
from math import sqrt,tanh,log,cosh,lgamma,pi
from scipy.linalg import expm
def eig(A):return np.linalg.eigvalsh(A)
def close(x,y):assert np.allclose(x,y,atol=2e-10,rtol=0)
def energy(A):return (A*A).sum()/16-abs(eig(A)).sum()/2
for h in [cells(128),torus(1,32),torus(3,3),lift(4,91)]:
    A=h.toarray().astype(float);n=len(A)
    close(energy(A),-n)
    nz=np.flatnonzero(A[0])[0]
    for j,t in [(nz,-1),(1,1),(nz,-2)]:
        B=A.copy()
        B[0,j]=B[j,0]=A[0,j]+t*(A[0,j] or 1)
        delta=energy(B)+n
        val=8-sqrt(64+4*t*abs(A[0,j])+t*t)+(abs(B[0,j])-abs(A[0,j]))/8
        close(delta,val)
        assert delta>0
    U=expm(1j*.4*A)
    close(U,np.cos(1.6)*np.eye(n)+1j*np.sin(1.6)*A/4)
    B=A.copy();B[0,nz]=B[nz,0]=0
    for time in [.1,.3,.7,1.,2.,3.]:
        leak=np.sum(abs(expm(1j*time*B)[(B==0)&(~np.eye(n,dtype=bool))])**2)/n
        assert leak<=16*(time+.25)**2*(energy(B)+n)/n+1e-13
    # Finite difference response to an onsite potential
    def density(l):
        H=-A.copy()
        H[0,0]+=l
        e,v=np.linalg.eigh(H)
        return (abs(v[:,e<0])**2).sum(axis=1)
    close((density(1e-4)-density(-1e-4))/2e-4,-(np.eye(n)[0]-abs(A[0])/16)/16)
print('4 optima, 12 single changes, 24 near-cage checks, 4 susceptibilities')
print('cost delete add flip %.10f %.10f %.10f'%(8-sqrt(61)-.125,8-sqrt(65)+.125,8-sqrt(60)))
for beta in [1,2,4,10]:
    F=lambda k:np.logaddexp(beta*sqrt(k)/2,-beta*sqrt(k)/2)/beta
    print('betaJ',beta,'16 window %.10f %.10f'%(2*(F(17)-F(16)),2*(F(16)-F(15))))
    if beta>=2:assert 2*(F(17)-F(16))<.125<2*(F(16)-F(15))
print('zero T window %.10f %.10f'%(sqrt(17)-4,4-sqrt(15)))
for l in [64,1024,65536,1000000]:
    n=32*l
    z=(48*lgamma(l+1)-lgamma(n+1))/log(10)
    print('L',l,'N',n,'log10 lower count over N! %.4f'%z)
