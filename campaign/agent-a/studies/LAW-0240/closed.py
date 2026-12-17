"""Finite population, energy exchange and constraint preservation."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ndtr
root=math.sqrt(6)
w=1.1
def quantities(y,g):
    a,H,s,v,q,p,tau,work=y
    A=np.exp(-s/root)
    n=.01/a**3
    U=.75*(1-A**2)**2
    Us=3*A**2*(1-A**2)/root
    z=q-g*s/w**2
    h=1+(p*p+w*w*z*z)/2
    e=A*h
    es=-e/root-A*g*z
    return A,n,U,Us,z,e,es
def run(s0,g,tol):
    init=[1,0,s0,0,0,0,0,0]
    A,n,U,Us,z,e0,es=quantities(init,g)
    init[1]=math.sqrt((U+n*e0)/3)
    def rhs(t,y):
        a,H,s,v,q,p,tau,work=y
        A,n,U,Us,z,e,es=quantities(y,g)
        return [a*H,-(v*v+n*e)/2,v,-3*H*v-Us-n*es,A*p,-A*w*w*z,A,es*v]
    sol=solve_ivp(rhs,(0,20),init,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,20,2001),dense_output=True)
    assert sol.success
    a,H,s,v,q,p,tau,work=sol.y
    A,n,U,Us,z,e,es=quantities(sol.y,g)
    assert max(abs(3*H*H-(v*v/2+U+n*e)))<1e-8
    assert max(abs(work-e+e0))<1e-8
    # Independent forced oscillator convolution on the proper worldline
    from scipy.integrate import simpson
    conv=simpson(A*g*s*np.sin(w*(tau[-1]-tau))/w,x=sol.t)
    assert abs(conv-q[-1])<1e-8
    from scipy.optimize import brentq
    end=brentq(lambda t:sol.sol(t)[6]-15,0,20)
    return np.r_[sol.y[:,-1],sol.sol(end)[[4,5]]]
def show(label,*args):print(label,*('%.8g'%v for v in args))
for g in [0.,.7]:
    data=[]
    for s in [-.1,.1]:
        coarse=run(s,g,1e-10)
        fine=run(s,g,2e-12)
        assert np.max(abs(fine-coarse))<1e-8
        show('g s0 a H s v q p tau work q15 p15',g,s,*fine)
        data.append(fine)
    dq,dp=(data[1]-data[0])[-2:]
    show('proper 15 q-only equal-prior error, coherent overlap',ndtr(-abs(dq)*math.sqrt(w/2)),math.exp(-(w*dq**2+dp**2/w)/4))
print('two tolerances, retarded response, Friedmann and detector exchange pass')
