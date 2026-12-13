# Clock forecasts (clocks.md): profile limits and two-profile drift, independent Liouville + sine-basis diagonalization
import numpy as np
from numpy.polynomial.legendre import leggauss
def V_of(lnD1,lnD2):  # V = H^2 - H', H=(lnD)'/2  (L=1)
    return lambda x: lnD1(x)**2/4 - lnD2(x)/2
def gaps(V,nmax=300,N=400,q=6000):
    xg,wg=leggauss(q); xg=(xg+1)/2; wg=wg/2
    vals=V(xg); n=np.arange(1,N+1)
    Sb=np.sqrt(2)*np.sin(np.outer(n,xg)*np.pi)
    M=(Sb*vals*wg)@Sb.T + np.diag((n*np.pi)**2)
    ev=np.linalg.eigvalsh(M)
    return ev[:nmax]-(n[:nmax]*np.pi)**2, np.sum(vals*wg)
pi=np.pi
cases={
 'sine 25(1+.3sin2pix)/16':( lambda x: 0.3*2*pi*np.cos(2*pi*x)/(1+0.3*np.sin(2*pi*x)),
                             lambda x: (-0.3*(2*pi)**2*np.sin(2*pi*x)*(1+0.3*np.sin(2*pi*x))-(0.3*2*pi*np.cos(2*pi*x))**2)/(1+0.3*np.sin(2*pi*x))**2),
 'gauss 1+.8exp':(None,None),
 'inv-square 2/(1+.2x)^2':(lambda x:-0.4/(1+0.2*x), lambda x:0.08/(1+0.2*x)**2),
 'secant 1.25sec^2(x/2)':(lambda x: np.tan(x/2), lambda x: 0.5/np.cos(x/2)**2),
}
g=lambda x: 0.8*np.exp(-((x-0.4)/0.15)**2); gp=lambda x: g(x)*(-2*(x-0.4)/0.15**2)
gpp=lambda x: g(x)*((2*(x-0.4)/0.15**2)**2-2/0.15**2)
cases['gauss 1+.8exp']=(lambda x: gp(x)/(1+g(x)), lambda x:(gpp(x)*(1+g(x))-gp(x)**2)/(1+g(x))**2)
for k,(d1,d2) in cases.items():
    gp_,mu=gaps(V_of(d1,d2))
    print(f'{k:28s} limit(mean V)={mu: .8f}  gap n=256: {gp_[255]: .8f}  n=1: {gp_[0]: .6f}')
# two-profile forecast D_j=(25/16)exp[0.2(1-cos 2pi j x)]
for j in (1,2):
    d1=lambda x,j=j: 0.2*2*pi*j*np.sin(2*pi*j*x); d2=lambda x,j=j: 0.2*(2*pi*j)**2*np.cos(2*pi*j*x)
    gp_,mu=gaps(V_of(d1,d2))
    for n,N in ((32,400),(64,800)):
        z=gp_[n-1]/pi**2
        print(f'j={j} n={n} N={N}: drift {N*(np.sqrt(n*n+z)-n):.6f} cycles')
print('tap amplitude sin(pi/128)=',np.sin(pi/128),'  budget 1/(64*800*64)=',1/(64*800*64))
