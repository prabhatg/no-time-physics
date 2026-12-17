import z3 as z
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import log_ndtr
from math import *
def query(name,yes,*clauses):
    s=z.Solver()
    s.set(timeout=12000)
    s.add(*clauses)
    r=s.check()
    print(name,r)
    assert r==(z.sat if yes else z.unsat)
    if yes:print('witness',*sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
R=z.RealVal
a,b,c,d,g,h,p,q,t,u=z.Reals('a b c d g h p q t u')
query('window',False,a<=1,b<=R('3.834'),a+b>=R('5.857'))
query('tilt_opens_window',True,a==0,b==6,g==1,h==-1,g+h==0)
query('uncertainty',False,a>=0,b>=0,a<=.01,b<=.01,c>=.36,c*c<=4*a*b)
query('squeezing_allowed',True,a==.01,b==.01,c==.001,c*c<=4*a*b)
query('kinetic',False,a>=0,b>=0,h>=0,t>=0,h*h<=8*a*b,2*a+t*t*b<t*h)
query('compact',False,q<=.005,c>0,d>=0,d*(a/2-1)>.6*c,c*q>=d*(a/2-1))
query('tail_rival',True,q==.001,a==2*q,g==1,b==2*g,h==.0001,8*g*q>=h*h,g-b+(2*q-a)*100<0)
query('linear_tilt',False,a>0,b>0,a*(2+a)==b*(2+b),a!=b)
query('tilt_alias',True,a>0,b>0,a*(2+a)+c==b*(2+b),a!=b)
query('wall_age',True,t>0,u>0,a>0,b>0,t!=u,a*t==b*u,c==1)
query('wall_width',True,t==u,t==1,a>0,b>0,a!=b,c>0,d>0,c*a==d*b)
query('same_ruler',False,a>0,b>0,c>0,c*a==c*b,a!=b)
query('rotation_counter',True,t>0,u>0,t!=u,c==1,d==1,c*t==d*u+2)
query('frozen_mark',True,a==b,t>0,u>t,c==0,a+t*c==b+u*c)
# Stress conditional on the transported first-arrival angle and an abrupt radiation bath.
M=2.435e18; f=sqrt(.938272*M); beta=1/sqrt(6)
rows=np.loadtxt('transfer.log',skiprows=1)
for stress,rho in [(.02,150),(1.,130),(2.,120)]:
    nu=sqrt(90*beta*M*stress/(pi*pi*rho*f))
    for j in (0,2,4):
        sig,angle=rows[j,8],rows[j,11]
        dx=pi/2-angle
        def hit(t,state):return state[0]-1.
        hit.terminal=True
        # N=ln a. For constant g_* radiation, epsilon_H=2, drag=1.
        def kick(T,v):return v[1],sin(v[0])-v[1]/nu
        sol=solve_ivp(kick,[0,100],[dx,0],events=hit,rtol=1e-10,atol=1e-13,method='DOP853')
        assert sol.success and len(sol.t_events[0])==1
        print('c g_rho seed omega/H distance/sigma logWrong NtoOne',*['%.8g'%x for x in (stress,rho,rows[j,0],nu,dx/sig,log_ndtr(-dx/sig),sol.t[-1]/nu)])
# A cold-subtracted heavy contribution of the same scale as the matter-sector vacuum.
required=3*(1555848.307**4/(3*M*M))*.002030978105*M/(4*beta)
for m in (45000,300000):
    scale=3*m**4/(16*pi*pi)
    print('m requiredDelta naiveDiracVacuum ratio at 0.5pct',m,'%.8g %.8g %.8g'%(required,scale,.005*required/scale))
