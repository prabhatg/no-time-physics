"""Full spinor overlaps on the unit sphere, energies in hbar c/R."""
import numpy as np
from scipy.special import sph_harm_y
from math import pi,hypot,sqrt
from scipy.optimize import brentq
def sphere(N):
    z,w=np.polynomial.legendre.leggauss(N)
    th,ph=np.meshgrid(np.arccos(z),np.arange(2*N)*pi/N,indexing="ij")
    w=w[:,None]*pi/N
    def spin(n,m,x,t,band):
        l=n-1
        def Y(k):
            return sph_harm_y(l,int(k),th,ph) if abs(k)<=l else np.zeros_like(th)
        u=sqrt((n-.5+m)/(2*n-1))*Y(m-.5)
        v=sqrt((n-.5-m)/(2*n-1))*Y(m+.5)
        b=np.sin(th)*np.exp(1j*ph)
        h=np.stack((u,v))
        f=np.stack((-u*np.cos(th)-b.conj()*v,-b*u+v*np.cos(th)))
        a=.5*np.arctan2(t*x,n)
        return h*np.cos(a)+f*np.sin(a) if band==1 else f*np.cos(a)-h*np.sin(a)
    err=0
    count=0
    for x in (0,.5,1,2):
      for t in (-1,1):
       for s in (-1,1):
        E=hypot(1,x)
        for q in range(-2,3):
            op=sqrt(4*pi/5)*sph_harm_y(2,q,th,ph)
            rev=(-1)**q*sqrt(4*pi/5)*sph_harm_y(2,-q,th,ph)
            i=spin(1,s/2,x,t,1)
            m=s/2+q
            total=norm=shift=0.
            for n in range(1,7):
              for band in (1,-1):
                e=band*hypot(n,x)
                a=0.
                if abs(m)<=n-.5:
                    f=spin(n,m,x,t,band)
                    a=np.sum(f.conj()*op*i*w)
                    back=np.sum(i.conj()*rev*f*w)
                    err=max(err,abs(a-back.conjugate()))
                    count+=1
                comp={2:(2-s*q)*(1-(2-x*x)/(E*e))/50,
                      3:(3+s*q)*(1+(3+x*x)/(E*e))/50}.get(n,0)
                err=max(err,abs(abs(a)**2-comp))
                norm+=abs(a)**2
                S=abs(a*(E+e)/2)**2
                total+=S
                if n>1:shift+=S/(E-e)
                if N==16 and s==t==x==1 and n in (2,3):
                    print('q n band M2 V2',q,n,band,f'{abs(a)**2:.10f}',f'{S:.10f}')
            err=max(err,abs(norm-1/5))
            if q==0:err=max(err,abs(total-(.5+.2*x*x)),abs(shift/E+(14+5*x*x)/60))
    assert err<1e-9,err
    print('nodes actual overlaps residual below 1e-9',N,count)
if __name__=='__main__':
    sphere(10)
    sphere(16)
    mi=5/(2*sqrt(2))
    for n in (2,3):
        rho=brentq(lambda r:r**3*hypot(n,r)-n*n*sqrt(2),1,3)
        for r in (1,rho):
            mf=r*r/(2*sqrt(2))+hypot(n,r)/r
            print("n radius gap absorption emission gap_MeV",n,r,mf-mi,(mf**2-mi**2)/(2*mi),
                  (mf**2-mi**2)/(2*mf),(mf/mi-1)*938.27209)
