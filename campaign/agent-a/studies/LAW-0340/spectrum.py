"""Positive spectral density representation, splitting the narrow peak near threshold."""
from scipy.integrate import quad_vec
from scipy.special import expi,j0,exp1
import numpy as np
from math import exp,sqrt,pi

def measure(r,m,areas,tol):
    a=m/r
    q=np.array([.25,1,4,16])
    def integrand(x):
        p=x*x*exp(-x)
        # Combine factors analytically at m=0 to avoid division by x^2.
        if a==0:dens=exp(-x)/((x*exp(-x)*expi(x)-1)**2+(pi*x*exp(-x))**2)
        else:dens=p/((a-x+p*expi(x))**2+(pi*p)**2)
        return dens*np.r_[1.,1/(q+r*x),j0(2*np.sqrt(x*r*areas))]
    knots=[0,1e-8,1e-5,.001,.01,.1,.5,1,2,5,10,20,40,80]
    if a:
        knots+=list(a+d*a*a for d in range(-32,33) if a+d*a*a>0)
    ks=sorted(set(knots))
    y,e=quad_vec(integrand,0,80,points=ks[1:-1],epsabs=tol,epsrel=tol,limit=1200)
    if a==0:y+=np.r_[1,1/q,np.ones(len(areas))]
    z=q/r; target=1/(m+q*(1-z*np.exp(z)*exp1(z)))
    return y,max(abs(y[0]-2/(1+a)**2),max(abs(y[1:5]+1/(r+m)-target))),e
if __name__=='__main__':
    with open('spectrum.dat','w') as out:
        for r in [4,16,64,256,1024,4096]:
            for m in [0,1]:
                area=np.array([0,1/256,1/16,1,.25/r,1/r,4/r,16/r])
                a,err,qe=measure(r,m,area,1.e-10);b,_,_=measure(r,m,area,1.e-8)
                gap=max(abs(a-b))
                assert max(err,gap)<1.e-7
                print('r m2 mass kernel(0,1/256,1/16,1) moving(1/4,1,4,16)/r err<1e-7',r,m,*['%.10g'%t for t in [a[0],*a[5:]]])
                for j,(x,y) in enumerate(zip(area,a[5:])):
                    print(r,m,j,'%.12g %.12g %.12g'%(x,y,j0(2*sqrt(m*x))),file=out)
