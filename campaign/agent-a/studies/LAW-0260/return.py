import numpy as np
from math import sqrt,pi,exp,log
from scipy.special import kn,roots_laguerre,roots_legendre
from scipy.integrate import solve_ivp
from bridge.hot import coeff
f2=2.435e18*.938272;B=pi**2/30;g=106.75
def gas(t):
 x=1/t
 n=t*kn(2,x)/(2*pi*pi)
 E=(x*kn(1,x)+3*kn(2,x))*t*t/(2*pi*pi)
 D=(x*x*kn(0,x)+5*x*kn(1,x)+12*kn(2,x))*t/(2*pi*pi)
 return B*t**4+E,B*t**4/3+n*t,4*B*t**3+D,n
def run(m,q,w0,order=32,fac=1,scat=0,join=0):
 z,wt=roots_laguerre(order)
 u,wu=roots_legendre(order//2)
 r=q/m
 H=pi*sqrt(g/90)*m*m/2.435e18
 kg=m**3/(32*pi*f2)*4*.08**2/pi**2/H
 kq=fac*12*r*q**3*(1-1/r**2)**2/(32*pi*f2*H*2*pi**2)
 def inv(t,a):
  b=r/t
  if min(b,r/a)>65:return 0.
  p=np.sqrt(z*(z+2*b))
  E=((z+b)[:,None]*(1+1/r**2)+p[:,None]*u*(1-1/r**2))/2
  # combine direct and reverse before quadrature
  return kq*t**3*((wt*p)@((E*(exp(-b)-np.exp(-b+E*(1-t/a))))@(wu/2)))
 def ode(N,y):
  t,a,w=y
  e,P,D,n=gas(a)
  h=sqrt((B*g*(t**4+w**4)+e)/(B*g))
  def power(t,Q):
   glu=kg*max(0,1-t*t)**1.5*(gas(t)[-1]-n)
   extra=scat*(m*t)**3*coeff(Q/(m*t),'trip',1.)*(t**4-a**4)*B/(H*f2)
   return (glu+extra)/h
  v=power(t,q)+inv(t,a)/h
  z=power(w,.001*sqrt(f2))
  return [-t-v/(4*B*g*t**3),(-3*(e+P)+z+v)/D,-w-z/(4*B*g*w**3)]
 T=2.
 delta=0
 if join:
  from scipy.optimize import brentq
  N,v,w,ax,t,th=np.loadtxt('blocked1511520.dat' if q==60000 else 'history1511520.dat').T
  i=np.where(t>m*join)[0][-1]
  assert abs((v[i]+w[i]+ax[i])/(v[-1]+w[-1]+ax[-1])-1)<1e-6
  old=t[i]/m
  T=brentq(lambda x:g*B*x**4+gas(x)[0]-(1+ax[i]/v[i])*g*B*old**4,old*.9,old*1.1)
  delta=log(old/T)+log(v[-1]/v[i])/4
  w0=w[i]/v[i]*(old/T)**4
  print('join',join,*['%.8g'%x for x in (N[i],old,T,w0,delta)])
 s=solve_ivp(ode,(0,6),[T,T,T*w0**.25],method='Radau',rtol=5e-8,atol=1e-11,max_step=.05)
 assert s.success and s.y.min()>0
 t,a,w=s.y[:,-1]
 d=(a/t)**4*2.85792356272/g;extra=7.44720466*(w/t)**4
 print(m,q,order,fac,scat,*['%.10g'%x for x in [a/t,w/t,d,extra,d+extra,log(T/t)-6+delta]],flush=True)
 return d+extra
print('m Q n carrierMultiplier greyMultiplier Ta/T Tprime/T axion mirror sum pivotShift')
for m,q,w0 in [(9059.32,60000,6.21e-7),(9032.08,90000,4.35e-6)]:
 for a,b in [(1,0),(1,1),(.1,1),(0,0)]:
  d=[run(m,q,w0,n,a,b) for n in [24,48]]
  assert abs(d[1]-d[0])<.001

 for j in [1,2,4]:run(m,q,w0,48,1,1,j)
