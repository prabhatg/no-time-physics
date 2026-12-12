"""O(4)-symmetric shooting for the breaking field with exact pullback metric."""
import numpy as np
from math import exp,sqrt,pi
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
def model(z):
    y=exp(-z);x=(1-y)/2
    b=1-x*x*y*y;k=3*z-.75*x**4
    g=1.5*b;gp=1.5*x*y*y*(2*x-y)
    P=3*exp(k)*y*y/b
    f=1-x/y+x**4/4
    V=P*x*x*f
    Vp=P*(x*x*(f*(1-1.5*x**3*y-gp/g)-.5/y+.5*x**3*y)+x*y*f)
    return V,Vp,g,gp
def shoot(z0,tol):
    V,F,G,_=model(z0)
    if V>=0:return 0,None
    e=1e-6/sqrt(1-V)
    init=[z0+e**2*F/(8*G),e*F/(4*G),e-V*e**3/18,0.,0.]
    def rhs(t,u):
        z,v,a,_,_=u
        V,F,G,D=model(z)
        K=.5*G*v*v;E=K-V
        A=sqrt(max(0.,1+a*a*E/3))
        return [v,(F-.5*D*v*v)/G-3*A*v/a,A,-2*pi*pi*a**3*V,4*pi*pi*a**3*(V+E/(1+A))]
    def under(t,u):
        V,_,G,_=model(u[0])
        return .5*G*u[1]**2-V
    def over(t,u):return u[0]
    over.terminal=under.terminal=True
    sol=solve_ivp(rhs,[e,60],init,rtol=tol,atol=tol*1.e-4,events=(under,over),method='DOP853',max_step=.1)
    assert sol.success and sol.status==1
    return (-1 if len(sol.t_events[0]) else 1),sol
def scan():
    root=brentq(lambda z:model(z)[0],1.,2.)
    print('start threshold',root,'control sign',shoot(.5,1e-10)[0])
    rows=[]
    for z in np.linspace(root+.0001,12,46):
        sign,sol=shoot(z,1e-10)
        rows.append([z,model(z)[0],sign,sol.t[-1],*sol.y[:,-1]])
    R=np.array(rows)
    print('under, over',sum(R[:,2]<0),sum(R[:,2]>0))
    np.savetxt('shots.csv',R,delimiter=',',comments='',fmt='%.12g',header='center,V,sign,time,z,v,a,trace,subtracted')
    for i in np.where(np.diff(R[:,2])!=0)[0]:
        for tol in (1e-9,1e-12):
            lo,hi=R[i:i+2,0]
            for j in range(46):
                mid=(lo+hi)/2
                sign,sol=shoot(mid,tol)
                if sign==R[i,2]:lo=mid
                else:hi=mid
            print('tol bracket endpoint sign rho values',tol,lo,hi,sign,sol.t[-1],sol.y[:,-1])
            print('scaled action',sol.y[-2,-1]*(2.435e18/1e3)**2)
            assert abs(sol.y[-1,-1]/sol.y[-2,-1]-1)<.01
if __name__=='__main__':scan()
