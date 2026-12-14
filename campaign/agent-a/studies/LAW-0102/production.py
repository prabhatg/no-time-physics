"""Freeze-in after instantaneous reheating. Energies in GeV, q=p/T at production."""
import json,numpy as np
from math import pi,sqrt,exp
from scipy.special import kv,gammaincc,gamma
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
B=json.load(open('benchmark.json'));p=B['GeV']
N=B['N'];v=p['v'];h=p['h'];g=B['g'];M=p['Mp']
def width(l):
    return N*l*l*v*v/(32*pi*h)*sqrt(1-2*l*v*v/h**2)
def mass(l):return sqrt(l/2)*v
def entropy(T,g):return (2*pi*pi/45)*g*T**3
def coeff(l,g):
    return width(l)*h**3/(pi*pi*entropy(h,g)*sqrt(pi*pi*g/90)*h**2/M)
def shape(R,bose=1):
    return quad(lambda x:x**3*sum(kv(1,k*x)/k for k in range(1,bose+1)),h/R,120,epsabs=1.e-13)[0]
def density(q,R,l):
    return coeff(l,g)*4*q**1.5*np.exp(-q)*gamma(1.5)*gammaincc(1.5,(h/R)**2/(4*q))
def distribution(R,l,n):
    q,w=leggauss(n);q=40*(1+q);w=40*w
    return q,w*density(q,R,l)
def calibrate(omega):
    f=shape(B['anchor_GeV'])
    return brentq(lambda l:mass(l)*coeff(l,g)*f*B['yield_factor']-omega,1e-16,1.e-7,xtol=1.e-26)
L=calibrate(B['omega']);m=mass(L)
def production():
    print('lambda m GeV width BR limit',L,m,width(L),width(L)/(width(L)+p['GammaSM']),B['br95'])
    for o in [B['omega']-B['omega_sigma'],B['omega']+B['omega_sigma']]:
        print('abundance calibration',o,calibrate(o),mass(calibrate(o)))
    print('lambda allowed by BR alone',brentq(lambda l:width(l)/(width(l)+p['GammaSM'])-B['br95'],1.e-12,.05))
    out=[]
    for R in B['reheat_GeV']:
        Y=coeff(L,g)*shape(R)
        omega=m*Y*B['yield_factor']
        print('TR yield omega Bose 75 100',R,Y,omega,omega*shape(R,20)/shape(R),omega*(g/75)**1.5,omega*(g/100)**1.5)
        for n in [192,384]:
            q,w=distribution(R,L,n)
            T=.002;r=(10.75/g)**(1/3);mom=q*T*r;E=np.hypot(mom,m)
            dr=entropy(T,10.75)*(w@E)/(7*pi*pi*T**4/120)
            fmax=max(density(q,R,L)*entropy(1,g)*2*pi*pi/(N*q*q))
            print('modes error mean_q fmax extra_energy/nu w_BBN',n,w.sum()/Y-1,w@q/Y,fmax,dr,(w@(mom*mom/E))/(3*(w@E)))
            assert abs(w.sum()/Y-1)<.001
        out.extend(np.c_[q*0+R,q,w])
    np.savetxt('shells.csv',out,fmt='%.12g',delimiter=',',header='TR_GeV,q,dY',comments='')
def plasma(n,T,mu):
    # Integrate electron and positron radial measures with both spin states. Thresholds explicit.
    t,w=leggauss(n);rad=30*T*(1+t);u=30*T*w*rad**2/pi**2
    me=p['electron'];E=np.hypot(rad,me);G=L*me/h**2
    fe=u/(1+np.exp((E-mu)/T));fp=u/(1+np.exp((E+mu)/T))
    A=E[:,None]*E;K=rad[:,None]*rad
    energy=(E[:,None]+E)*fe[:,None]*fp
    out=0.
    for z,W in zip(t,w):
        s=2*(me**2+A-K*z)
        rate=N*G**2/(64*pi)*np.maximum(0,s-4*me**2)*np.sqrt(np.maximum(0,1-4*m*m/s))/(2*A)
        out+=W/2*np.sum(rate*energy)
    # Natural units. Conservative cross section estimate for s e -> s e.
    cm=5.0677307e13;R=1.e6*cm;erg=1.602176634e-3;second=1/6.582119569e-25
    return out,out*(4*pi/3*R**3)*erg*second,(fe.sum()+fp.sum())*G**2/(4*pi)*R
if __name__=='__main__':
    production()
    for mu in (0.,.15):
        for n in (48,96):
            print('plasma mu n Q, erg/s, optical scale',mu,n,*plasma(n,.03,mu))
    rho=.4/(5.0677307e13)**3
    dv=-L*rho/(2*h*h*m*m)
    print('gas density GeV^4, dln v, vibr/electronic fixed & run',rho,dv,dv/2,dv*7/18)
