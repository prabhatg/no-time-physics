"""Read normalized difference noise, then compare with independent static log."""
import numpy as np
from scipy.special import roots_legendre,k0
from pathlib import Path
from math import sqrt,pi
def fmt(*v):return ' '.join('%.10g'%x for x in v)
def primitive(z):
    return -(z+4)*np.exp(-z/2)
def noise(x,t,a,n=120):
    def angular(k):return k-np.sin(k)
    if t!='box':
        m=float(t)
        return angular(np.sqrt(np.maximum(0,(x-a*m)*(x+a*m))))/((1+.5*m)*np.exp(-.5*m))
    # Integrate dt over [.3,3.7] exactly at the moving endpoint by m=(x/a)sin(theta).
    low=np.arcsin(np.minimum(1,.3*a/x))
    high=np.arcsin(np.minimum(1,3.7*a/x))
    z,w=roots_legendre(n)
    theta=low[:,None]+(high-low)[:,None]*(1+z)/2
    k=x[:,None]*np.cos(theta)
    return ((k*angular(k))@w)*(high-low)/(2*a*(primitive(3.7)-primitive(.3)))
def read(t,N):
    step=np.log(600)/N
    x=.05*np.exp(step*(.5+np.arange(N)))
    wt=2/pi*x*x*k0(x)*step
    y,z=[noise(x,t,a) for a in (1,2)]
    assert np.min(y-z)>=-1e-12
    # Inward acceleration is positive. Swapping readout order flips its sign.
    a=wt@y; b=wt@z
    return a,b,wt@(y-z),wt@((1.001*y)-z)
if __name__=='__main__':
    print('mr D1 D2 difference signed_error half_to_main main_to_double 0.1percent_bias')
    for row in Path('static420.log').read_text().splitlines()[1:]:
        t,*v=row.split(); d1,d2,diff,rad=map(float,v)
        low=read(t,2048)[2];high=read(t,8192)[2]
        a,b,d,shift=read(t,4096)
        print(t,fmt(a,b,d,d-diff,d-low,high-d,shift-d))
        assert abs(d-diff)<.0001 and (1-1/sqrt(2))*rad-1e-12<=diff<=rad+1e-12
    assert read('0',4096)[2]==0
    print('zero-source drive, zero coupling, baseline reversal',fmt(0.,0.,-read('1',4096)[2]))
    # Vacuum assumption control. A stationary excited massless state with n=1 for
    # 1<=omega*r/c<=2, fixed physical frequency. Retarded free force unchanged.
    x=.05*np.exp(np.log(600)*(.5+np.arange(4096))/4096)
    wt=2/pi*x*x*k0(x)*np.log(600)/4096
    occ=lambda a:np.where((x>=a)&(x<2*a),1.,0.)
    print('occupied massless, inferred difference, true',fmt(wt@(2*(occ(1)-occ(2))*(x-np.sin(x))),0))
    print('source vertex doubled, inferred D1, true',fmt(read('1',4096)[0],2*read('1',4096)[0]))
