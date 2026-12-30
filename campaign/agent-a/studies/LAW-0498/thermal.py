"""Dimensionless equilibrium envelope. Input K_total and kBT in meV."""
from math import tanh,cosh,sinh,sqrt,exp,log
from statistics import NormalDist
kb=.08617333262145
hbar=.65821195695 # meV ps
def r(x):return x/tanh(x) if x else 1.
def w(x):return x*tanh(x)
def root(R):
    assert R>=1
    l,h=0,R
    for j in range(80):
        m=(l+h)/2
        if r(m)<=R:l=m
        else:h=m
    return (l+h)/2
# Table I, DOI 10.1063/5.0211165. H2O and D2O, DINS near melting only.
data=[('iceH',270,157,2,52,5),('iceD',274,108,2,60,4),('liquidH',276,155,2,51,5),('liquidD',280,112,2,61,3)]
def envelope(T,Et):
    R=2*Et/(3*kb*T)
    x=root(R)
    return R,x,(R-1)/R,w(x)/R
def transfer(Th,Kh,Td,ratio=2):
    x=root(2*Kh/(3*kb*Th))
    return 1.5*kb*Td*r(x*Th/(Td*sqrt(ratio)))
if __name__=='__main__':
    n=0
    for i in range(1,111):
        x=i/10
        s,c=sinh(x),cosh(x)
        rp=(s*c-x)/s**2
        wp=(s*c+x)/c**2
        r2=2*(x*c-s)/s**3
        w2=2*(c-x*s)/c**3
        assert w2*rp-wp*r2<0 and rp>0
        z=(w2*rp-wp*r2)*s**3*c**3
        assert abs(z-(.5*(cosh(4*x)-1)-x*sinh(4*x)/2-2*x*x))<1e-10*max(1,abs(z))
        assert abs(root(r(x))-x)<1e-11
        for j in range(0,121):
            u=j/10
            assert r(u)-1<=w(u)+1e-11
            assert w(u)<=w(x)+wp/rp*(r(u)-r(x))+1e-11
            n+=1
    print('support-line pairs',n)
    print('R xstar W/R lower upper, conservative one-sigma-input extremes, local 1/sqrt(F_T) range ps at E_R=1 meV')
    for name,T,H,dH,O,dO in data:
        for species,E,dE in [(name[-1],H,dH),('O',O,dO)]:
            R,x,l,h=envelope(T,E)
            print('%s %s %.7g %.7g %.8g %.8g %.7g %.7g %.7g %.7g'%(name,species,R,x,l,h,envelope(T,E-dE)[2],envelope(T,E+dE)[3],hbar/sqrt(16*(E/3)*h),hbar/sqrt(16*(E/3)*l)))
    for i in (0,2):
        name,T,H,dH,O,dO=data[i]
        _,td,D,dD,od,sd=data[i+1]
        for ratio in (2.,1.999):
            y=transfer(T,H,td,ratio)
            s=(transfer(T,H+dH,td,ratio)-transfer(T,H-dH,td,ratio))/2
            z=(D-y)/sqrt(s*s+dD*dD)
            print('%s isotope ratio %.6g prediction %.9g propagated %.8g observation %.7g z %+.7g logLR %.7g'%(name,ratio,y,s,D,z,-z*z/2))
        print('oxygen change meV %+.7g nominal z %+.7g'%(od-O,(od-O)/sqrt(sd*sd+dO*dO)))
    # Two normal modes with same K and mass. Weights chosen by rotation.
    for R in (1.5,3.,4.5):
        for lo,hi in ((.3,8.),(.01,300.),(.0001,1e5)):
            a=(R-r(lo))/(r(hi)-r(lo))
            assert 0<a<1 and abs((1-a)*r(lo)+a*r(hi)-R)<1e-10
            W=(1-a)*w(lo)+a*w(hi)
            assert R-1<W<w(root(R))
            print('R %.3g low %.3g high %.3g hot weight %.8g W %.10g upper %.9g'%(R,lo,hi,a,W,w(root(R))))
