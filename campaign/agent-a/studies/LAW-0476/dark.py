"""LAW-0476 conditional unit-response audit, Python, NumPy and SciPy.
All masses in GeV. This is a feasibility calculation, not an event search.
"""
from math import pi,sqrt,cos,log
import numpy as np
from scipy.stats import poisson
from scipy.special import gammaincinv
from numpy.polynomial.legendre import leggauss
mp,md,mn=0.93827208943,1.875612945,0.93956542194
def phi(s,a,b):
    return np.sqrt(np.maximum(0.,(s-(a+b)**2)*(s-(a-b)**2)))/(8*pi*s)
def unit(E,edge,extra,lo=0,hi=100,n=48):
    # Integrate dU dV [dY] where U=M_miss^2, V excludes chi, Y = X pair.
    # The LAW-0467 dimensionless normalization absorbs identical-particle
    # symmetry, vertex factors, matching and the unknown nuclear response.
    s=md**2+2*md*E
    low=max(edge,lo);top=min(sqrt(s)-mp,hi)
    if low>=top:return 0.0
    mS=edge/(1+sqrt(6)) if extra else 0.
    m=(edge-mS)/2
    x,w=leggauss(n)
    x=(x+1)/2;w=w/(4*pi)
    U=low**2+(top**2-low**2)*x
    total=0.
    for u,wu in zip(U,w*(top**2-low**2)):
        V=edge**2+(u-edge**2)*x
        if extra:
            span=(np.sqrt(V)-mS)**2-4*m*m
            Y=4*m*m+np.outer(span,x)
            interior=span*((phi(V[:,None],np.sqrt(Y),mS)*phi(Y,m,m))@w)
        else:
            interior=phi(V,m,m)
        res=(u-edge**2)*np.dot(w,phi(u,np.sqrt(V),0.)*(u-V)/(2*sqrt(u))*interior)
        total+=wu*phi(s,mp,sqrt(u))*res
    return total*.38937937e9/(2*(s-md**2))
if __name__=="__main__":
    lum=1.;acc=.2
    s99=gammaincinv(6,.99)
    assert abs(poisson.sf(5,s99)-.99)<1e-10
    print('10 bins n>=6 b<=1 family size <= %.9g s99 %.9g sigma99 pb %.9g'%(10*poisson.sf(5,1),s99,s99/lum/acc))
    for tag,E,edge,extra in [('466-low',.3,mn*sqrt(1.5),0),('466-high',2.5,5.26*mp*12/37,0),
             ('467-fit',2.5,mn*(1+sqrt(6))/2.4,1),('467-low',2.5,mn*(1+sqrt(6))/(2*.859135),1),
             ('467-high',2.5,5.26*mp*12/37*(1+1/sqrt(6)),1)]:
        low,step=(.95,.025) if E<1 else (1.9,.05)
        a=[unit(E,edge,extra,low+i*step,low+(i+1)*step) for i in range(10)]
        j=int(np.argmax(a));h=a[j]
        z=unit(E,edge,extra,low+j*step,low+(j+1)*step,n=72)
        assert abs(h/z-1)<1e-4
        print('%s W %.7f Emin %.7f E %.2f Wmax %.7f bin [%.3f,%.3f] response_pb %.7g coeff99 %.7g'%(tag,edge,((mp+edge)**2-md**2)/(2*md),E,sqrt(md**2+2*md*E)-mp,low+j*step,low+(j+1)*step,h,sqrt(s99/(acc*lum*h))))
        if tag=='467-fit':
            h0=unit(2.,edge,extra,n=64)
            assert abs(h0/.005279401988-1)<1e-5
            c=3.790249743e-20
            print('LAW-0467 unit integral at 2 GeV %.9g pb. Fit accepted mean in best 2.5 GeV bin %.7g. Required pb^-1 %.7g'%(h0,c*c*acc*h*lum,s99/(c*c*acc*h)))
    # Table II, CLAS nucl-ex/0405019, mean E=2.458 GeV, 90-100 degrees.
    solid=2*pi*(cos(pi/2)-cos(pi*100/180))
    print("CLAS ordinary pn 90-100 deg c.m. bin pb %.5f +/- %.5f stat +/- %.5f syst"%tuple(1000*x*solid for x in (.250,.125,.017)))
    flux=1e7;days=32;gcm3=.17
    full=days*86400*flux*10*gcm3/2.014*6.02214076e23*1e-36
    print('Illustrative CLAS-like full live broadband inverse pb %.7g, if all at E0=3.1 GeV with 1/E flux in 2.45-2.55 %.7g'%(full,full*log(2.55/2.45)/log(.95/.20)))
