"""Planck density test with a tabulated radiation trace. eV unless labeled."""
from math import pi, exp, sqrt, log
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.interpolate import CubicSpline
from numpy.polynomial.polynomial import polyval, polyder

M, T0, gs0 = 2.435e27, 2.348e-4, 3.91
H100 = 1e5/3.0856775814913673e22 * 6.582119569e-16
critical_h2 = 3*M**2*H100**2
baryon = .02237*critical_h2
cdm = .1200*critical_h2
old = 9.7125e-12
i,a,b,c,d=np.loadtxt('table.csv',delimiter=',',skiprows=1).T
assert np.all(i==np.arange(12))
def pair(x,a,b):
    p,q=polyval(x,a),polyval(x,b)
    return p/q,(polyval(x,polyder(a))*q-p*polyval(x,polyder(b)))/q**2

class Plasma:
    def __init__(self,scale=1.,direct=False):
        # Integrate in log(T/GeV), anchoring at exactly 100 GeV
        x=log(100.)+np.arange(-2000,14001)*.0005
        T=np.exp(x)*1.e9
        g,gp=pair(x,a,b)
        u,up=pair(x,c,d)
        tau=scale*4*u/(1+u)
        tp=scale*4*up/(1+u)**2
        slope=(4-tau+tp)/(1-tau)
        lnr=cumulative_simpson(slope,x=x,initial=0.)
        C=pi**2/30
        lnr+=log(C*g[2000]*(1e11)**4)-lnr[2000]
        self.bias=np.max(abs(np.exp(lnr)/(C*g*T**4)-1))
        if direct:lnr=np.log(C*g*T**4)
        self.maps=CubicSpline(lnr,np.c_[x,tau],extrapolate=False)
        assert min(tau)>0 and max(tau)<1 and min(slope)>0
    def trace(self,rg):
        x,t=self.maps(log(rg))
        return exp(x)*1e9,t

def root(Y,V,r):
    return (np.sqrt(V*V+(1+Y)*(4*r+Y*Y))-V)/(2*(1+Y))
class Model:
    def __init__(self,m,plasma):
        self.m=m
        self.C=3*M*M*m*m
        self.p=plasma
        self.lnC=log(self.C)
    def solve(self,start,end,initial,tol=2e-10):
        def rhs(n,X):
            Y,V=X
            r=exp(-4*n)
            tau=self.p.maps(self.lnC-4*n)[1]
            h=root(Y,V,r)
            f=4/((4-tau)*h)
            return V*f,(tau*r-Y-3*h*V)*f
        sol=solve_ivp(rhs,(-.5*log(start),-.5*log(end)),initial,rtol=tol,atol=tol*1e-10,method='DOP853',dense_output=True)
        assert sol.success
        Y,V=sol.y
        r=np.exp(-4*sol.t)
        h=root(Y,V,r)
        assert np.min(1+Y)>0 and np.min(h)>0
        assert np.max(abs(((1+Y)*h*h+h*V-Y*Y/4)/r-1))<1e-12
        ratio=(Y**2+V**2/(1+Y))/(4*r)
        return sol.sol, max(ratio), max(abs(Y))
    def cold(self,sol,L,offset=True):
        r=L**(-2.)
        Y,V=sol(.5*log(L))
        h=root(Y,V,r)
        T,tau=self.p.trace(self.C*r)
        R=self.C*r
        g=R/(pi**2/30*T**4)
        gs=g*(1-tau/4)
        t1=self.p.maps(log(R),1)[1]
        E=tau*r
        U=-(4-tau)*h*r*(tau+t1)
        if not offset:E=U=0.
        dens=self.C/4*((V-U)**2/(1+Y)+(Y-E)**2)/sqrt(1+Y)
        return dens*(T0/T)**3*gs0/gs/baryon

def vals(*xs):
    return ' '.join('%.8g'%v for v in xs)
if __name__=='__main__':
    print('baryon cdm ratio rectangle',vals(baryon,cdm,cdm/baryon,(.12-.0024)/(.02237+.00030),(.12+.0024)/(.02237-.00030)))
    tab=Plasma()
    print('max relative g discrepancy',vals(tab.bias))
    for t in [100.,160.,300.,1.e3,3.e3,1.e4,3.e4]:
        u=pair(log(t),c,d)[0]
        g=pair(log(t),a,b)[0]
        tau=4*u/(1+u)
        print('T_GeV gfit tau trace_over_T4',vals(t,g,tau,tau*g*pi**2/30))
    for m,prior,rival in [(.0063,508960,1.59980),(.0134,650660,1.68067),(.020,737060,1.71724)]:
        print('m_meV previous ratio and excess',vals(1.e3*m,prior*old/baryon,prior*(rival-1)*old/baryon))
        model=Model(m,tab)
        print('T_GeV for hGR 100 1 .1 1/400 1/800',vals(*(model.p.trace(model.C*x**2)[0]/1e9 for x in [100,1,.1,1/400,1/800])))
        for start,Y in [(100,0),(100,.004),(1,0),(.1,0)]:
            initial=(Y,Y**2/(4*start)-start*Y)
            sol,peak,top=model.solve(start,1/800,initial)
            first=model.cold(sol,400)
            last=model.cold(sol,800)
            fine=model.cold(model.solve(start,1/800,initial,tol=1e-11)[0],800)
            assert abs(last/fine-1)<1.e-6
            print('hGR Y ratio400 ratio800 raw800 peak absY',vals(start,Y,first,last,model.cold(sol,800,False),peak,top))
            if start==100:
                if Y==0:ref=last
                else:print('matched relative and ratio excess',vals(last/ref,last-ref))
        for plasma in (Plasma(direct=True), Plasma(scale=.5), Plasma(scale=2)):
            test=Model(m,plasma)
            alt=test.cold(test.solve(100,1/800,(0,0))[0],800)
            print('alternate ratio and factor',vals(alt,alt/ref))
