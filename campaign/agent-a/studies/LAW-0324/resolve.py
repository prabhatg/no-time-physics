from gauge import abelian,eigsh
from order import *
from weyl import profile
from scipy.sparse import diags
from gauge import graph
def trial(n):
    T,L,_=graph(n,0,0)
    h=np.sqrt(2)/n;T=-T/(2*h);Z=.5*h*(L-.25*(-1.)**np.arange(n-1))**2
    def gap(F):
        H=T+diags(Z@F)
        v=np.random.default_rng(324800+n).normal(size=len(L))
        w,q=eigsh(H,k=2,which='SA',tol=1e-10,v0=v)
        assert np.linalg.norm(H@q-q*w)<1e-7
        return (w[1]-w[0])**2
    x=np.arange(1,n)/n
    b=gap(0*x)
    assert abs(b-(2*np.sin(np.pi/(2*(n+1)))/h)**2)<1e-7
    out=[n,gap(1+x*0)-b]
    if n<=18:
        u=np.arange(1,4096)/4096
        for a,k in [(.45,2),(.7,2),(.9,2),(.7,3)]:
            f=2*np.sin(np.pi*u)**2@profile(u,1-u,a,k,-1)/4096
            r=profile(x,1-x,a,k,-1)
            scale=2*np.sin(np.pi*x)**2@r/n
            out.extend([(gap(r)-b)/f,scale/f-1])
    print('n effective mass² then oscillating cuts with projection error',fmt(*out),flush=True)
    return out
if __name__=='__main__':
    A=np.array([trial(n) for n in [10,12,14,16,18]])
    y=trial(20)[1]
    for i in [0,1]:
        print('extrap',i,fmt(*np.polyfit(1/A[i:i+4,0],A[i:i+4,[1,2,4,6,8]],1)[1]))
    print('last flat inverse-size extrap',fmt(np.polyfit(1/np.array([14,16,18,20]),np.r_[A[-3:,1],y],1)[1]))
    for n,R in zip([4,6,8,10],np.loadtxt('priorColor.dat').reshape(4,10,3)):
        print('color relative removed',n,fmt(*(1-R[1:,1]/R[0,1])))
