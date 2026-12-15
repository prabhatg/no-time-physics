"""Independent exact small-strength bounds. V vertices exclude h."""
from fractions import Fraction as Q
from grid import grid
from itertools import product
import z3 as z
h,r,x,y,t,u=z.Reals('h r x y t u')
def check(name,*terms):
 s=z.SolverFor('QF_NRA')
 s.add(*terms)
 assert s.check()==z.unsat,name
 print(name,'unsat')
dom=[h>0,200000*h<=1,r>=0,r<=150*h]
check('field form',x>=0,y>=0,x*x<=200,y*y<=6,4*x*y>=140)
check('relative norm',*dom,140*h+11600*h*h>150*h)
check('lower crossing',*dom,50*(1-r)<=24)
check('upper crossing',*dom,x>=0,8-10-x>=0)
check('inverse remainder',*dom,24*(11600*h*h*(1-r)+r*r)*10**6>=21*(1-r))
check('block square',r>-1,(1+r)*(x+r*y/(1+r))**2-r*r*y*y/(1+r)!=(1+r)*x*x+2*r*x*y)
check('second resolvent',r>-1,(1+r)*(1-r)+r*r!=1)
check('Schur symmetric',x*x+y*y==1,r>=0,t-2*r*x*y<t-r)
check('energy strip',*dom,x>=-50*h*h,x<=10*h*h,z.Or(10**6*x>1,10**6*x< -1))
check('boost factor',x>=Q(1999999,10**6),x<=Q(2000001,10**6),t>=0,t*t==x*x+4,
      z.Or(10000*t<=14141*x,10000*t>=14143*x))
check('rationalized target',t*t==x*x+4,u*u==y*y+4,(t-u)*(t+u)!=(x-y)*(x+y))
check('diagonal vertex necessity',r>=0,t*t==2,t>0,t*r==1,2*r*r!=1)
for W,L,m in product([8,16],[16,32,48,64],[0,1]):
 raw=list(map(int,grid(W,L,2,1,m).split()[5:]))
 w=[Q(v,10**10) for v in raw[:L]]
 b=[Q(v,10**5) for v in raw[L:]]
 assert min(w)==1 and min(b)>0 and max(b)==1
 J=[]
 for p in (0,L//W):
  assert 2*w[p]<Q(17,6)
  assert all(w[i]+w[(2*p-i)%L]-2*w[p]>Q(1,200) for i in range(L) if i!=p)
  def emit(labels,private):
   v={}
   for a,q in product([0,1],range(L)):
    state=list(labels)
    state[a]^=1
    mom=[p,p]
    mom[a]=(p-q)%L
    key=(*state,*mom,q,a if private else 0)
    assert key not in v
    v[key]=b[p]*b[mom[a]]
   return v
  def gram(v,u):
   return sum(val*u.get(k,0)/(w[k[2]]+w[k[3]]+w[k[4]]-2*w[p])/L for k,val in v.items())
  a=emit((1,0),False);c=emit((0,1),False);d=emit((1,0),True)
  assert gram(a,a)==gram(c,c)==gram(d,d)
  assert gram(a,c)==2*b[p]**4/L
  J.append(gram(a,c))
 e=Q(42,10**6)
 lo=Q(14141,10000)*(J[1]-e)/(J[0]+e)
 hi=Q(14143,10000)*(J[1]+e)/(J[0]-e)
 assert (Q(99,100)<lo<=hi<Q(101,100)) if m else (Q(140,100)<lo<=hi<Q(143,100))
 print(W,L,m,lo*10**6//1,-(-hi*10**6//1))
