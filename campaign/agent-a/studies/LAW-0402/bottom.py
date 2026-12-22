"""Uniform lower barrier for the printed EH positive branch + one-loop transfer.
Same yt/yb ODE as LAW-0401. Solver checks the inward derivative inequalities."""
from z3 import Reals, Solver, RealVal as R, unsat
t,b,T,B,G,X,F,H,r=Reals('t b T B G X F H r')
def test(tag,*xs):
    s=Solver()
    s.add(*xs)
    print(tag,s.check())
    assert s.check()==unsat
# descending flow divided by 2h, G=(9/4)g2^2+8 g3^2
ft=G+F+17*X/12-(9*t+3*b)/2
fb=G+F+5*X/12-(9*b+3*t)/2
fp=[B>R('.079'),B<R('.081'),T>0,T<R('.51'),X>0,3*(T-B)==X,
    F==6*B+X/12,G>=0]
test('UV lower b face',*fp,b==B,t>=0,t<=T,fb<0)
test('UV t/b upper face',*fp,b>=B,t*B==b*T,ft>fb)
test('top square cap',0<=G,G<=12,0<=X,X<=1.28,0<=F,F<=.6,b>=0,t==4,ft>=0)
test('SM lower drift bound',0<=G,0<=X,F==0,0<=t,t<=4,0<b,b<=.079,fb<=-6.36)
test('max exponent',H>0,H<.00634,r>0,r<=41,2*H*r*R('6.36')>=4)
test('square margin',R('.079')/81<=R('.031')**2)
# Direct arithmetic for the rectangular bounds, use 3.14159 < pi < 3.14160.
p=Reals('pi')[0]
g,l=R('3.29'),R('-4.51')
X0=96*p*g*5*(1-4*l)/(41*18*(1-2*l)**2)
F0=-16*p*g*(96+l*(-235+l*(103+56*l)))/(12*(3+2*l*(-5+4*l))**2)
B0=(F0-X0/12)/6
from z3 import Or
test('printed coefficients',p>3.14159,p<3.14160,Or(X0<=0,X0>=1.28,B0<=.079,B0>=.081,
     B0+X0/3>=.51,F0<=0,F0>=.6,16*p*p*R('.00634')<=1))
test('gauge maximum',0<=r,r<=.648,0<=G,G<=1.17,9*r*r/4+8*G*G>12)

# Numerical illustration using the 0401 DOP853 integrator
from math import pi,log,exp,sqrt
import numpy as np
from scipy.integrate import solve_ivp
h=1/(16*pi*pi)
l=-4.51
fg=3.29*5*(1-4*l)/(18*pi*(1-2*l)**2)
fy=-3.29*(96+l*(-235+l*(103+56*l)))/(12*pi*(3+2*l*(-5+4*l))**2)
g20,g30=.64779,1.162873848
b2,b3,by=-19/6,-7,41/6
X=fg/(h*by)
B=(fy/h-X/12)/6
T=B+X/3
def gauge(mu,g,b,uv):
    # squared coupling from crossover towards the UV or IR.
    inv=1/g**2-2*h*b*L
    if uv:
        e=exp(-2*fg*mu)
        return e/(inv-h*b/fg*(1-e))
    return 1/(inv-2*h*b*mu)
def integrate(top_shift=0.,bottom_shift=0.,start=1450.,direct=False,target=173.):
    # Rival terms above crossover are -h * shift * g3^2 * yi.
    # Both vanish at the UV fixed point with zero Jacobian in g3.
    def rhs(uv):
        def f(mu,y):
            Xrun=X if uv else 1/(1/X-2*h*by*mu)
            U=gauge(mu,g20,b2,uv)
            V=gauge(mu,g30,b3,uv)
            t,b=exp(2*y[0]),exp(2*y[1])
            c=9*U/4+8*V
            return [h*(4.5*t+1.5*b-c-17*Xrun/12) - (fy+h*top_shift*V if uv else 0),
                    h*(4.5*b+1.5*t-c-5*Xrun/12) - (fy+h*bottom_shift*V if uv else 0)]
        return f
    def step(y,start,stop,uv):
        v=solve_ivp(rhs(uv),(start,stop),y,method='DOP853',rtol=1e-12,atol=1e-14)
        assert v.success
        return v.y[:,-1]
    z0=np.log([sqrt(T),sqrt(B)])
    zc=z0 if direct else step(z0,start,0.,True)
    ti,bi=np.exp(step(zc,0.,-L+log(target/173),False))
    tc,bc=np.exp(zc)
    return tc,bc,3*(tc**2-bc**2)/X,ti,bi
for k in [18,19,20]:
    L=log(10**k/173)
    print('log10 K, ytK ybK splitRatio yt173 yb173',k,*('%.6f'%v for v in integrate()))
