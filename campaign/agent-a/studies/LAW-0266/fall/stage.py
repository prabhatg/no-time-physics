from bridge import calc,nat,G,H,f
from math import *
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def show(name,*args):print(name,*['%.9g'%x for x in args])
M=2.435e18
eps=f/(sqrt(6)*M)
ratio=9059.32**3/(32*pi*f*f*H)
Efinal=log(1e8)
def launch(K):
    N,theta,d1,d2=calc([.1,nat,0,1,K,1],"fluid")
    show('K N theta',K,N,theta)
    for data,check,arrival in [d1,d2]:
        show('check N theta density',*check)
        show('arrival N theta logR',*arrival)
        for row in data:
            show('logk P1e9 rms_angle corr rms_logR',*row)
            assert row[-1] < 1e-8
    return N,theta,d2[-1][-1],d2[0]
def evolve(B,rate,xi,lR=0.,extra=0.,tol=1e-11):
    # derivative with respect to B and N fluid transfer with angular kinetic set to zero
    alpha=4-xi+extra; b=1-xi
    def rhs(t,y):
        m,n,dm,dn=y
        L=3+ratio*rate*exp(t/2)
        D=alpha-b*m
        return m*(1-L/D),1/D,(1-L*alpha/D**2)*dm,b*dm/D**2
    sol=solve_ivp(rhs,[-lR,Efinal],[1-B,0.,-1.,0.],method='DOP853',rtol=tol,atol=tol*1e-3,max_step=.5)
    assert sol.success and np.min(sol.y[0])>=-1e-9 and np.max(sol.y[0])<=1+1e-9
    m,n,dm,dn=sol.y[:,-1]
    return n-Efinal/4,dn,m
def family(N,theta,lR):
    print('ratio eps', '%.10g %.10g'%(ratio,eps))
    targets=[]
    for rate in (1,3):
        for xi in (0.,.01,.03):
            for B in [0.,.5,.9,1.]:
                shift,der,m=evolve(B,rate,xi,lR)
                show('rate xi B shift dN/dB m residual',rate,xi,B,shift,der,m,N+shift-33.0203971)
                assert abs(m)<1e-4
            fun=lambda g:evolve(g,rate,xi,lR)[0]+N-33.0203971
            if fun(1.)>0:
                print('no central calibration');continue
            B=brentq(fun,0.,1.)
            depth=sqrt(-log(1-B))
            shift,der,m=evolve(B,rate,xi,lR)
            der2=(fun(B+.00001)-fun(B-.00001))/.00002
            assert abs(der-der2)<1.e-6
            for step in [-1.e-4,1.e-4]:
                s=evolve(B,rate,xi,lR+step)[0]
                assert abs((s-shift)/step)<.5
            change=evolve(B,rate,xi,lR,0.,1e-12)
            assert abs(change[0]-shift)<1e-10
            factor=der*(-2*depth*sin(theta)*(1-B))
            show('calibrated rate xi B depth sensitivity dN/dthetaPerUnit',rate,xi,B,depth,der,factor)
            targets.append((rate,xi,B,depth,factor))
    return targets

def main():
    N,theta,lR,data=launch(130)
    N2,t2,r2,d2=launch(350)
    assert np.max(abs(data-d2))<1e-4
    for val in [data,d2]:
        _,pp,aa,cc,_=val[0]
        q=aa*aa*1.e9
        m=2*cc*aa*sqrt(pp*1.e9)
        show('P Q m',pp,q,m)
        assert 2.1024<=pp<=2.1027 and .00464<=q<=.00467 and .0011<=m<=.00121
    targets=family(N,theta,lR)
    for rate,xi,B,depth,factor in targets:
        for spurion in [0,2,-2,20,-20,100,-100]:
            r=spurion*factor
            def powers(s):
                k,P,a,c,e=s.T
                return P+1.e9*(2*c*a*r*np.sqrt(P*1.e-9)+a*a*r*r)
            p=powers(data)
            tilt=1+log(p[1]/p[2])/.1
            tilt2=1+log(powers(d2)[1]/powers(d2)[2])/.1
            assert abs(tilt-tilt2)<1e-4
            show('rate xi spurion transfer P1e9 ns pass',rate,xi,spurion,r,p[0],tilt,int(abs(p[0]-2.1)<.021 and abs(tilt-.965)<.001))
if __name__=='__main__':main()
