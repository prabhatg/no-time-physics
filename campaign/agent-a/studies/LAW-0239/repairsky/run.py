"""Flat FRW scalaron test. All dimensional inputs in eV."""
from math import pi, sqrt, gamma, exp, log
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jv
from z3 import Reals, SolverFor, unsat
M, target, T0, g0, g = 2.435e27, 9.7125e-12, 2.348e-4, 3.91, 106.75
C = pi*pi*g/30
D = 2**.25*gamma(1.25)*sqrt(2/pi)
def prove(name,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==unsat
    print(name, 'unsat')
y,v,h,r,t = Reals("y v h r t")
eq=(1+y)*h*h+h*v-r-y*y/4
dv=-3*h*v-y+t*r
dr=-(4-t)*h*r
dh=y/2-2*h*h
prove('Friedmann propagation',v*h*h+(2*(1+y)*h+v)*dh+h*dv-dr-y*v/2+4*h*eq != 0)
prove('expanding root derivative nonzero',1+y>0,h>0,r>0,eq==0,2*(1+y)*h+v<=0)
prove('Einstein constraint',eq==0,(2*(1+y)*h+v)**2 != v*v+(1+y)*(4*r+y*y))
prove('radiation solution', y==0,v==0,t==0,eq==0,(dv**2+(h*h-r)**2)!=0)
def H(Y,V,R):
    P=1+Y
    return (np.sqrt(V*V+P*(4*R+Y*Y))-V)/(2*P)
def calc(m):
    th=(3*M*M*m*m/C)**.25
    K=3*M*M*m*m/8
    A=sqrt(target/((.75*M*M*m*m)*D*D*2**1.5*(T0/th)**3*g0/g))
    print('m_meV %.1f  Ustar_TeV %.6f  Kpow1/4_TeV %.6f  Yregular %.6g  sigma_eV %.6g'%
          (m*1e3,th/1e12,K**.25/1e12,A,A*M*sqrt(1.5)))
    def tau(n,mode):
        U=th*exp(-n)
        if mode=='ideal': return 0.
        q=min(1.,max(0.,log(U/5e11)/log(2)))
        return (1 if mode=='on' else q*q*(3-2*q))/(C*log(U/1.9e8)**2)
    def solve(start,end,ic,mode='smooth',tol=2e-10):
        def rhs(n,X):
            Y,V=X
            R=exp(-4*n)
            t=tau(n,mode)
            h=H(Y,V,R)
            a=4/((4-t)*h)
            return a*V,a*(-3*h*V-Y+t*R)
        sol=solve_ivp(rhs,(start,end),ic,rtol=tol,atol=tol*1e-8,method='DOP853')
        assert sol.success
        R=np.exp(-4*sol.t)
        Y,V=sol.y
        h=H(Y,V,R)
        assert np.min(1+Y)>0 and np.min(h)>0
        assert np.max(abs(((1+Y)*h*h+h*V-Y*Y/4)/R-1))<1e-12
        ratio=(Y**2+V**2/(1+Y))/(4*R)
        return sol.y[:,-1],(max(abs(Y)),max(ratio),max(abs(h/np.sqrt(R)-1)))
    def cold(X,L):
        Y,V=X
        P=1+Y
        e=(.75*M*M*m*m)*(V**2/P+Y**2)/sqrt(P)
        return e*(sqrt(L)*T0/th)**3*g0/g/target
    a,b=log(th/1e12),log(th/5e11)
    f1,f2=.5*log(400),.5*log(800)
    assert 0<a<b<f1
    n0=-log(10)
    x=exp(2*n0)/2
    ic=A*2**.25*gamma(1.25)*x**(-.25)*np.array([jv(.25,x),-jv(1.25,x)])
    test=solve(n0,f2,ic,'ideal')[0]
    assert abs(cold(test,800)-1)<.005
    print('regular ideal rho/target %.5f, tau_star %.6g'%(cold(test,800),tau(0,'smooth')))
    for F in (3,10,30):
        n=-log(F)
        def run(tol,initial=(0,0)):
            X,p=solve(n,a,initial,'on',tol)
            Z,q=solve(a,b,X,'smooth',tol)
            W,u=solve(b,f1,Z,'ideal',tol)
            B,d=solve(f1,f2,W,'ideal',tol)
            return cold(W,400),cold(B,800),np.max([p,q,u,d],axis=0),X
        early,late,peaks,X=run(2e-10)
        fine=run(1e-11)[1]
        assert abs(late/fine-1)<1e-6
        assert abs(late/early-1)<.01
        assert peaks[0]<.01 and peaks[1]<.01
        print('start %2dx   rho400 %.5g   rho800 %.5g   sampled max |Y| %.4g   Es/rad %.4g   |H/Hgr-1| %.4g   tolerance relative <1e-6'%
             (F,early,late,*peaks))
        if F==10:
            Y=.004
            V=(Y**2/4-F**4*Y)/F**2
            assert abs(H(Y,V,F**4)-100)<1e-12
            rival=run(2e-10,[Y,V])
            assert abs(rival[1]/run(1e-11,[Y,V])[1]-1)<1e-6
            assert abs(rival[1]/late-1)>.01
            print('matched H 100   Y .004   V %.8g   rho800 %.6g   ratio to baseline %.6g'%
                 (V,rival[1],rival[1]/late))
            fast=solve(a,f2,X,'ideal')[0]
            end=solve(b,a,[0.,0.])[0]
            back=solve(a,n,end,'on')[0]
            Z=solve(n,a,back,'on')[0]
            W=solve(a,b,Z)[0]
            null=cold(W,exp(2*b))
            assert null<1e-8
            print('abrupt at 1 TeV rho800 %.6g   inverse initial Y %.7g   V %.7g   forward residual energy proxy <1e-8 target'%
                  (cold(fast,800),*back))
for m in (.0063,.0134,.020):
    calc(m)
