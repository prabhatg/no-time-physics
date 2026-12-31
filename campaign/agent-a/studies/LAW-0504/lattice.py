"""Parity-even phase response at a fixed pi-flux saddle, normalized per site and flavor."""
import numpy as np
from math import sqrt,log,asinh,pi
from numpy.polynomial.legendre import leggauss
EP=1.22089e19
me=.000510999
def calc(m,n):
    # octant, three equal sectors, largest k=t; integrate symmetrized coefficient.
    u,w=leggauss(n)
    u=(u+1)/2;w=w/2
    W=w[:,None]*w[None,:]
    top=asinh(pi/(2*m))
    out=np.zeros(7)
    for a,b in zip(u,w):
        t=m*np.sinh(a*top)
        X=np.sin(t)**2
        Y=np.sin(t*u[:,None])**2
        Z=Y.T
        R=m*m+X+Y+Z
        e=h=d=0.
        for x,y,z in [(X,Y,Z),(Y,Z,X),(Z,X,Y)]:
            e+=(1-y)*(R-y)/R
            h+=(1-x)*(1-y)*(1-5*x*y/R**2)
            d+=x*((2-y-z)*(x+m*m)+(y-z)**2)/(2*R)
        g=8*3/pi**3*t*t*top*m*np.cosh(a*top)*b
        wt=g*W
        j=wt/(24*R**1.5)
        # Kinetic energy at fixed total squared hopping, alternating bonds.
        A=X+Y+Z
        out+=np.array([(j*e).sum(),(j*h).sum(),(j*d).sum(),wt.sum(),
            *[(wt*np.sqrt((A+r*r*(3-A))/(1+r*r))).sum() for r in (0,.2,1)]])
    E,B,D,norm,*energy=out
    return E,B,D,norm,energy
def main():
    print('m n K_E K_B positive difference Ward residual quadrature normalization v ratio')
    for m in (1.,.3,.1,.03,.001,1e-8,1e-14,me/EP):
        vals=[]
        for n in ([24,48,96] if m>.0001 else [64,128,224]):
            E,B,D,norm,energy=calc(m,n)
            vals.append([E,B,D])
            print('%.8g %d %.10g %.10g %.10g %.3g %.3g %.10g'%(m,n,E,B,D,max(abs(E-B-D),1.e-12),max(abs(norm-1),1e-12),sqrt(B/E)))
        assert max(abs(E-B-D),abs(norm-1))<1e-9
        assert np.max(abs(np.subtract(vals[-1],vals[-2])))<2e-6
    print('fixed rms mean |energy| gapless r=0,.2,1',*['%.9f'%x for x in energy])
    print('log coefficient %.10g E constant %.10g B constant %.10g'%(1/(3*pi*pi),E+log(m)/(3*pi*pi),B+log(m)/(3*pi*pi)))
    v=sqrt(B/E)
    print('v deficit %.10g soft threshold MeV %.10g'%(1-v,me*1000/sqrt(1-v*v)))
    print('fractional speed gap at 104.5 GeV %.10g allowed %.10g'%(
        sqrt(1-(me/104.5)**2)-v,(me/104.5)**2/(1+sqrt(1-(me/104.5)**2))))
    print('per flavor inverse alpha %.10g N target %.10g'%(4*pi*sqrt(B*E),137.035999177/(4*pi*sqrt(B*E))))
    print('magnetic counterterm per flavor %.10g relative tolerance for 1.2e-11 %.10g'%(D,2*E*1.2e-11/D))
    print('ln cutoff/gap target assuming log regime %.10g'%(3*pi*pi*D/(2*1.2e-11)))
    # Witness: leading low-frequency radiation in an empty linear nondispersive medium.
    # d^2E/dx d(energy) = alpha/(hbar*c_ph) * energy * (1-vph^2/v_e^2).
    # c_ph supplies unit conversion for the radiation alpha convention.
    for hi in [1,10,100,1000]:
        loss=(hi**2-.25*hi**2)*(1-B/E/(1-(me/104.5)**2))/(2*137.036*1.973269804e-7)
        print('band %.1f to %.1f eV conditional straight track eV/m %.8g'%(hi/2,hi,loss))
if __name__=='__main__':main()
