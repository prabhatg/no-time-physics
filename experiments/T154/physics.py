"""Prediction solver: incoming massive geodesic in areal radius, outgoing markers and static geometry."""
from common import *
from scipy.integrate import solve_ivp
def arm(m,r,b):return quad(lambda x:1/math.sqrt(f(m,x)),r,b)[0]
def echo(m,r,b):return 2*math.sqrt(f(m,b))*(b-r+2*m*math.log((b-2*m)/(r-2*m)))
def pre(s,launch,v):
 m,b=s['m'],s['b'];home=s['planes'][0];g=.56;dwell=.08
 T=math.sqrt(1-g*g)/g*arm(m,home,b)+dwell
 u_launch=launch-dwell/math.sqrt(f(m,b))-(1/g-1)*(b-home+2*m*math.log((b-2*m)/(home-2*m)))
 return T,u_launch
def since(s,k,rule,r,lo,hi):
 return quad(lambda t:math.sqrt(f(mass(s,k,t,rule),r)),lo,hi,points=[q for q in (0,.36*s['D'],.48*s['D'],.55*s['D'],s['D']) if lo<q<hi],epsabs=2e-10)[0]
def orbit(s,k,u0,vmag,rule):
 b=s['b'];m=s['m'];prior,home_launch=pre(s,u0,vmag)
 w=(1+vmag)/math.sqrt(1-vmag*vmag)/math.sqrt(f(m,b))
 def rhs(r,z):
  u,w,t=z;m=mass(s,k,u,rule);v=(1/(w*w)-f(m,r))/2
  return [1/v,m*w/r**2/v,1/w/v]
 sol=solve_ivp(rhs,(b,s['planes'][1]),[u0,w,prior],t_eval=s['planes'],rtol=2e-10,atol=2e-12,method='DOP853',max_step=.035)
 events=[]
 for r,(u,w,t) in zip(s['planes'],sol.y.T):
  m=mass(s,k,u,rule);v=(f(m,r)*w*w-1)/(f(m,r)*w*w+1)
  age=since(s,k,rule,r,-2.,u)
  events.append((u,t,v,age,ticks(1.8*t),ticks(4.4*t),home_launch))
 return events
def physical(s,k,rule='matched'):
 m=s['m'];b=s['b'];a=s['a'];dm=drop(k,s['q'],s);end=m-dm
 rows={}
 for r in s['planes']:
  rows[f'rod/{r}']=arm(end,r,b)-arm(m,r,b)
  rows[f'radar/{r}']=echo(end,r,b)-echo(m,r,b)
  for v in (.18,.5,.85):
   u=v*s['D']
   rows[f'frequency/{r}/{v}']=math.sqrt(f(mass(s,k,u,rule),r)/f(mass(s,k,u,rule),b))-math.sqrt(f(m,r)/f(m,b))
 for label,r in [('annular',s['planes'][0]),('outer',4.)]:
  for v in (.18,.5,.85,1.):
   mm=mass(s,k,v*s['D'],rule)-m if r<b else 0.
   rows[f'tide/{label}/{v}']=2*mm/r**3
 # This uses the spherical Weyl scalar times two. In null fluid it isolates the Coulomb part.
 dep=b*(math.sqrt(f(end,b))-math.sqrt(f(m,b)))
 rows.update(emitter_release=s['q']*k,field_flux=dm,receiver_heat=.25*dep,receiver_bond=.75*dep,
             exterior_mass_change=0.,support_area_work=0.)
 def pressure(u):
  mm=mass(s,k,u,rule); h=1e-5
  mp=(mass(s,k,u+h,rule)-mass(s,k,u-h,rule))/(2*h)
  def term(m,md):return m/(b*b*math.sqrt(f(m,b)))-md/(b*f(m,b)**1.5)+math.sqrt(f(m,b))/b
  return (term(s['exterior'],0.)-term(mm,mp))/(8*math.pi)
 rows['support_pressure']=pressure(.18*s['D'])-pressure(-1)
 return rows
