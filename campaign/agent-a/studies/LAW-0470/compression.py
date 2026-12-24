"""Test residue inversion for many charge channels with a common affinity."""
from counts import *
from scipy.linalg import expm,block_diag
def repair(G,D):
    m=D+2
    vals=[1/G(np.exp(2j*pi*j/m)) for j in range(m)]
    d=np.fft.fft(vals)/m
    assert max(abs(d.imag))<1e-8
    d=d.real
    assert abs(d[1])>1e-10
    h=d[-1]/d[1]
    assert 0<h<1
    c=np.zeros(D+1)
    c[0]=d[0]
    c[1]=d[1]
    for k in range(2,D+1):
        c[k]=(d[k]-h**(m-k)*d[m-k])/(1-h**m)
    return -np.log(h),lambda z:1/(c[0]+sum(c[k]*(z**k+h**k*z**(-k)) for k in range(1,D+1)))
def test(S,Z,r,theta):
    n=len(Z)
    z=sorted(Z)
    D=int(sum(z[n-n//2:])-sum(z[:n//2]))
    G=lambda x:pgf(S,Z,r,x)
    a,P=repair(G,D)
    err=max(abs(G(np.exp(1j*t))-P(np.exp(1j*t))) for t in np.linspace(.01,6.27,251))
    assert max(abs(a-theta),err)<1e-8
    out(n,'span bins inferred pass',D,D+2,a,err<1e-8)
if __name__=='__main__':
    for nu in [1.5,2.5]:
        S,Z,r,a=config('B',nu)
        for k in [1,2,3]:
            test(block_diag(*([S]*k)),np.tile(Z,k),np.tile(r,k),a)
    rng=np.random.default_rng(470)
    for n in [3,4,5,6,8]:
        A=rng.normal(size=(n,n))
        S=expm(.45j*(A+A.T))
        Z=np.arange(n)-n//2
        a=.31
        r=np.exp(-2-a*Z)
        test(S,Z,r,a)

def alias_example():
    from scipy.optimize import root
    S,Z,r,a=config('B',2.5)
    t=residues(lambda z:pgf(S,Z,r,z),3)
    w=.70
    rp=np.exp(-mu*2.5/T-w*Z)
    def matrix(x):
        b,c=x
        return expm(1j*np.array([[0.,b,c],[b,0,0],[c,0,0]]))
    def f(x):return residues(lambda z:pgf(matrix(x),Z,rp,z),3)[:2]-t[:2]
    sol=root(f,[.41,.08],tol=1e-11)
    b,c=sol.x
    assert max(abs(f(sol.x)))<1e-10 and abs(w-a)>.1
    out('mod3 matched, true affinity, alternative, mixing b c',*t,a,w,b,c)
    for A,R in [(S,r),(matrix(sol.x),rp)]:out('mod4',*residues(lambda z:pgf(A,Z,R,z)))
if __name__=='__main__':alias_example()
