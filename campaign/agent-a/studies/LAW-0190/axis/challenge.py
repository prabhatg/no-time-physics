"""Static inverse and thermodynamic intervention at symmetric large N."""
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from math import acosh, sinh, sqrt
import sys

class Integral:
    def __init__(self,n):
        a,w=leggauss(n)
        a=(1+a)/2
        w=w/2
        # q1 is largest absolute momentum, positive octant. d3q / pi^3.
        x,y,z=np.meshgrid(a,a,a,indexing='ij')
        if '--pilot' in sys.argv:
            s=x**2
            jac=6*x*s**2
        else:
            s=np.sinh(5*x)/np.sinh(5)
            jac=15*np.cosh(5*x)/np.sinh(5)*s**2
        self.W=(jac*np.einsum('i,j,k->ijk',w,w,w)).ravel()
        assert abs(sum(self.W)-1)<1.e-11
        self.Q=np.pi*np.array([s.ravel(),(s*y).ravel(),(s*z).ravel()])
        self.b=.5*np.prod((2+np.cos(self.Q))/3,0)
    def line(self,u):
        c=(1.5+u)/self.b-2
        s=np.sqrt((c-1)*(c+1))
        r=1/(self.b*s)
        return c,s,r
    def Tad(self,u,T):
        c,s,r=self.line(u)
        if T:
            w=(1/(c+s))**T
            return self.W@(r*(1+w)/(1-w))
        return self.W@r
    def gap(self,bare,lam,T):
        f=lambda u:u-2*lam*self.Tad(u,T)-bare
        if f(0)>=0:return None
        return brentq(f,0,3,xtol=1.e-14)
    def static(self,u,T):
        c,s,r=self.line(u)
        w=(1/(c+s))**T
        return self.W@(r*r*((1+w)/(1-w)*c/s+2*T*w/(1-w)**2))
    def pair(self,u):
        c,s,r=self.line(u)
        delta=2*s*s
        rs=2*c*s*r*r
        def pi(m):
            return self.W@(rs/(delta-2*np.sinh(m/2)**2))
        return pi
    def velocity(self,u,M,h):
        c,s,r=self.line(u)
        cm=2*np.sinh(M/2)**2
        D=2*s*s-cm
        dM=self.W@(2*c*s*r*r*np.sinh(M)/D**2)
        # average external axis over all 3 and sign over both directions
        t=0
        base=2*c*s*r*r/D
        for q in self.Q:
            for a in [h,-h]:
                b=self.b*(2+np.cos(q+a))/(2+np.cos(q))
                d=(1.5+u)/b-2
                t2=np.sqrt((d-1)*(d+1))
                den=(c-1)*d+(d-1)+s*t2-cm
                t+=self.W@((s*d+c*t2)*r/(b*t2*den)-base)
        return sqrt(-2*M*t/(6*h*h*dM))
    def branch(self,u,inv):
        out=[float('nan')]*5
        if u==None:return ['noGap',*out]
        e=acosh(1+2*u)
        out[0]=sqrt(u)
        out[1]=sqrt(e*(1+2*u/3)/sinh(e))
        p=self.pair(u)
        if inv<=p(0):return ['neg',*out]
        if inv>=p(2*e):return ['noPole',*out]
        M=brentq(lambda y:p(y)-inv,0,2*e,xtol=1.e-14)
        out[2]=M
        h=min(sqrt(u),sqrt((2*e-M)*e))*.015
        a,b=[self.velocity(u,M,v) for v in [h,h/2]]
        out[3]=(4*b-a)/3
        out[4]=abs(b-a)
        return ['pole',*out]

def rows(n):
    I=Integral(n)
    for m in [.1,.05,.025,.0125]:
        u=m*m
        inv=I.pair(u)(1.5*acosh(1+2*u))
        g=1/inv
        bare=u-2*g*I.Tad(u,0)
        for T in (16,32,64):
            U=I.gap(bare,g,T)
            P=I.static(U,T)
            direct=sum(I.W@(1.5+U-I.b*(2+np.cos(2*np.pi*i/T)))**(-2) for i in range(T))/T
            assert abs(direct-P)<1.e-9
            naive=inv-I.static(u,T)
            for ratio in (1.,.51,4.):
                lam=g*ratio
                b=U-2*lam*I.Tad(U,T)
                assert abs(U-I.gap(b,lam,T))<1.e-10
                pert=1.e-6
                deriv=(I.Tad(I.gap(b-pert,lam,T),T)-I.Tad(I.gap(b+pert,lam,T),T))/(2*pert)
                density=P/(1+2*lam*P)
                assert abs(deriv-density)<1e-5
                assert abs(.5*(1/density-1/P)-lam)<1e-10
                up=I.gap(b,lam,2*T)
                status,*result=I.branch(I.gap(b,lam,0),inv)
                if ratio==1:
                    assert status=='pole' and abs(result[0]-m)<1.e-9
                yield [status,m,T,g,ratio,b,naive,sqrt(U),inv-P,density,
                       sqrt(up) if up is not None else -1,
                       inv-I.static(up,2*T) if up is not None else float('nan'),*result]
if __name__=='__main__':
    ref=list(rows(int(sys.argv[1])))
    test=list(rows(int(sys.argv[2])))
    print('vacuum m T g lambda/g bare fixedInv mu thermalInv chiD mu2T inv2T mVac cLine MVac cPair step')
    for a,b in zip(ref,test):
        print(b[0],*('%.9g'%x for x in b[1:]),flush=True)
        if a[0]!=b[0]:print('classification drift',a[0],b[0])
    A,B=[np.array([q[1:] for q in tab]) for tab in (ref,test)]
    print('max change',*('%.3g'%x for x in np.nanmax(abs(B-A),axis=0)))
