"""Exploratory finite resolution, common phase, abundance and propagation controls."""
import numpy as np
from scipy.integrate import quad
from math import pi,cos,log
import csv
def scaled(s,m,isF,xi):
    if s<=4*m:return np.zeros(3)
    b=np.sqrt(1-4*m/s)
    if isF:return np.array([b**3*(1-.4*b*b),b**3*(1-b*b),b-b**3/3])
    return np.array([.4*b**5,4*b*(1-6*xi+2*m/s)**2,b**3/3])
def spect(s,xi):
    return sum(scaled(s,m,False,xi) for m in [1.,1.,4.])+sum(scaled(s,m,True,xi) for m in [0.,3.,3.])
def integrate(g,S):
    cuts=[0,4,12,16,S]
    return sum(quad(g,x,y,epsabs=1e-9,epsrel=1e-12)[0] for x,y in zip(cuts,cuts[1:]))
def test():
    print('3-site uniform. S xi H F gainToleranceFor1percentH')
    for row in list(csv.DictReader(open('bands.csv')))[:3]:
        S=float(row['factor'])*float(row['U'])
        for xi in [1/6,0.]:
            a,b,j=[integrate(lambda s:s*spect(s,xi)[i],S) for i in range(3)]
            H=(2*S*S*spect(S,xi)[0]/3-a/3-j)/(96*pi*pi)
            F=-(a+b-j)/(416*pi*pi)
            assert abs(H/float(row["H"])-1)<1e-6
            if xi==1/6:assert abs(F/float(row["F"])-1)<1e-6
            print(*('%.9g'%x for x in [S,xi,H,F,.01*float(row['rho_log'])*96*pi*pi/j]))
    print('charge-2, opposite twist stabilization trial, angles in radians')
    def E(c):
        def L(s):
            d=s*(s+3)**2
            return s*np.log1p(4*c/(d+2*(1-c)))/(8*pi*pi)
        return quad(L,0,np.inf,epsabs=1e-12)[0]
    def phase(x):return 2*E(cos(x))-E(cos(2*x))
    for x in [0,.01,.25,pi/2,pi]:
        print('%.7g %.10g'%(x,phase(x)))
    assert phase(.01)>phase(0)>0>phase(pi)
    print('SU3 n=3 fundamental and adjoint, trivial then center-symmetric')
    for v in [3*E(1),E(1)+2*E(-.5),8*E(1),2*E(1)+6*E(-.5)]:
        print('%.9g'%v)
    print('all fundamental phases at center', '%.9g'%(3*E(-.5)))
    print('n=3 added curvature from pinning 1-cos(phi) must exceed', '%.9g'%quad(
        lambda s:(2+2*s*(s+3)**2/(s*(s+3)**2+4))/(8*pi*pi*(s+3)**2),0,np.inf)[0])
    # Ring abundance and the propagation threshold are conditional on the 0353 energy interpretation.
    T=2.7255*8.617333262e-5*(4/11*10.75/106.75)**(1/3)
    n0=1.202056903159594/pi**2*(T/1.973269804e-5)**3
    print('m_meV nPerReal_cm3 thermalOmegaPerReal numberNeeded_cm3 phiPeak_eV freq_Hz')
    for m in [5.1121e-3,6.37654e-3,7.96135e-3]:
        print(*('%.8g'%x for x in [m*1000,n0,n0*m/10536.7,.120*10536.7/m,
            np.sqrt(2*.120*10536.7*(1.973269804e-5)**3)/m,m/4.135667696e-15]))
    print('stellar mode kHz largest propagating mass in eV')
    for v in [3.01366611,3.4924972]:print(v,'%.8g'%(4.135667696e-12*v))
    print('white counts nested fraction 1/4 in 1/2 total8 fixed constant vs centered signs',
        8*.25*(1-.5),8*.25)
    print('maximum toy white fraction at 1/16 rms if remaining variance nonnegative',16/256)
if __name__=='__main__':test()
