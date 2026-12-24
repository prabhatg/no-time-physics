"""Local adiabatic loss from positive bands only, with varying thermal profile."""
from flux import *
from scipy.integrate import simpson
def drain(branch,qi,h,N,cells):
    q=np.linspace(.99*qi,qi,cells+1)
    J=np.array([sum(integrate(branch,b,N,h,q=k)[0] for b in bands) for k in q])
    dt=rho**2*simpson(1/J,x=q)
    out(branch,qi,h,N,cells,'Jmin Jmax dt_seconds Hdt',min(J),max(J),dt*6.582119569e-25,H*dt)
    return dt
def cross(nu,p,h):
    S,Z,ne,w,err=scatter('wall',nu,h,p=p)
    ext=np.arange(len(Z))<ne
    f=1/np.expm1(mu*nu/T)
    L=np.zeros((2,2))
    for i in range(ne):
        for j in range(i+1,len(Z)):
            mark=np.array([Z[j]-Z[i],nu*(1.-ext[j])])
            L+=abs(S[j,i])**2*f*(1+f)*np.outer(mark,mark)
    return L
def matrix(band):
    x,v=leggauss(16)
    p,g=leggauss(6)
    a,b=band
    M=sum(c*u*cross(.5*(b+a+(b-a)*y),.5*sqrt((1+t)/2),.1) for y,c in zip(x,v) for t,u in zip(p,g))
    M*=(b-a)*.5**2/(32*pi*pi)
    out('band',a,'L11 L12 L22 Schur normalized ratio',M[0,0],M[0,1],M[1,1],np.linalg.det(M)/M[0,0]**2)
if __name__=='__main__':
    for b in bands:matrix(b)
    for k,q in [('warmA',1277.456),('warmA',q0),('warmB',q0)]:
        a=drain(k,q,.125,48,4)
        b=drain(k,q,.08,96,8)
        assert abs(a/b-1)<.05
