"""First variation of a weak static causal interval. Coordinates in radius units."""
from math import sqrt,log,pi
import numpy as np
from flint import arb as A,ctx
ctx.prec=192
from scipy.special import roots_legendre
def derivative(R,v,g,n):
    # t' = sign*(s-T), s in [0,T], sign + at early cone.
    w=1/sqrt(1-v*v)
    T=1/w
    x,z=roots_legendre(n)
    s=T*(1+x[:,None,None])/2
    u=x[None,:,None]
    y=s*(1+x[None,None,:])/2
    weight=T*s*z[:,None,None]*z[None,:,None]*z[None,None,:]/4
    vol=2*pi*T**4/3
    determinant=surface=0.
    for sign in [1,-1]:
        def phi(t):
            return ((R+w*(y*u+v*t))**2+y*y*(1-u*u))**(-.5)
        bulk=(3*g-1)*y*y*phi(sign*(s-T))
        cone=-(1+g)*s*s*w*w*(1+sign*v*u)**2*phi(sign*(y-T))
        determinant+=2*pi*np.sum(weight*bulk)/(4*vol)
        surface+=2*pi*np.sum(weight*cone)/(4*vol)
    return np.array([determinant,surface,determinant+surface])
# derivative() above is from LAW-0367 gravcheck.py. Reader below uses no coordinates
# from individual events, only the externally prescribed supports and calibration.
from scipy.integrate import quad
from scipy.stats import binomtest
from math import exp
N=10**14
mu=.001
rng=np.random.default_rng(368777)
def endpoints(r):
    a=A(r); v=A(1)/2
    L=((a+v)/(a-v)).log()/v
    return -A(3)/4*((1-a*a/v**2)*L+2*a/v**2), -(1+v*v)/(1-v*v)*L/2
def decode(ns,near,far,ln):
    # Input difference of normalized counts divided by applied strength.
    p,q,u,v,k=ns
    gain=-3*p/4
    def angle(read,b):
        m,h=b
        return (read/(2*gain)-m-h)/(h-m)
    return p/q,angle(u,near),angle(v,far),(3*k/gain+1)/ln-1
def show(k,n):
    ci=binomtest(int(k),n).proportion_ci(confidence_level=.99)
    return '%d [%.5f,%.5f]'%(k,ci.low,ci.high)
ln=A(2).log()
for g in [1,0,-1]:
    # Raw first variations in expected event rates
    u=[]
    for r,v in [(3,0),(6,0),(3,.5),(6,.5)]:
        num=derivative(r,v,g,24)[2]
        check=derivative(r,v,g,12)[2]
        m,p=endpoints(r)
        expected=((1-g)*m+(1+g)*p)/2 if v else -1/A(r)
        print('g R v mean slope',g,r,v,'%.11f'%num)
        assert max(abs(num-float(expected)),abs(num-check))<1e-8
        if v and g==1:assert abs(1-float(m/p))>.3
        u.append(4*num)
    # Coordinate delay with fixed radial endpoints. Both shift equally at fixed areal radii.
    k=quad(lambda r:(1+g)/r,3,6)[0]-1
    u.append(k/3)
    proper=k-g*log(2)
    print('radar, proper clamp, deflection factor','%.11f %.11f %.4f'%(k,proper,(1+g)/2))
    assert abs(proper-(log(2)-1))<1e-12
    b,c=endpoints(3),endpoints(6)
    truth=[-4/A(3),-4/A(6),*[2*((1-g)*m+(1+g)*p) for m,p in (b,c)],((1+g)*ln-1)/3]
    vals=decode(truth,b,c,ln)
    print('Arb means',*[x.str(12) for x in vals])
    assert all(x.contains(y) and float(x.rad())<1e-42 for x,y in zip(vals,[2,g,g,g]))
    streams=[]
    for slope in u:
        ref=rng.poisson(N,256)
        on=rng.poisson(N*(1+mu*slope),256)
        streams.append((on-ref)/(mu*N))
    estimates=decode(streams,tuple(map(float,b)),tuple(map(float,c)),log(2))
    for name,s,y in zip(['ratio','near','far','radar'],estimates,[2,g,g,g]):
        delta=np.abs(s-y)
        print(name,'rms %.8f'%np.sqrt(np.mean(delta**2)),*[show(sum(delta<=cut),256) for cut in (.01,.00002)])
# Actual static delay beyond the tangent model at fixed isotropic locations.
for m in (0,.02):
    dt=quad(lambda r:exp(2*m/r),3,6)[0]
    t=3*(exp(2*m/3)-1)
    assert 3+2*m*log(2)<=dt+1e-12<=3+t+1e-10
    print('mass signal time, within 3.01 matter, field',m,'%.10f'%dt,dt<=3.01,3<=3.01)
    assert (dt<=3.01)==(m==0)
print('Cassini gamma-1, 3 errors',.000021-3*.000023,.000021+3*.000023)
for name,g,gp in [('GR',1,-39.2),('scalar',1,0),('conformal',-1,0)]:
    z=(g-1-.000021)/.000023
    spin=(gp+37.2)/7.2
    print(name,'z Cassini and GPB WE, illustrative score %.6f %.6f %.6f'%(z,spin,z*z+spin*spin))
    assert (abs(z)<3)==(g==1) and (abs(spin)<3)==(name=='GR')
print('common GR/scalar geodetic residual %.6f'%((-6606.1+6601.8)/18.3))
