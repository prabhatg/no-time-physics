from cuts import z0,Z,common,alloc
import sys
sys.path.insert(0,'pair')
import matching as m
from flint import arb as A
from z3 import *
x,y,z,c=Reals('x y z c')
r=SolverFor('QF_NRA');r.add(z>0,x*z==16*y*y,c==8*x,c*z!=128*y*y)
assert r.check()==unsat
s=128*A.pi()**2/z0
assert A('3.99')<s<A('4.01')
print('s, e² lower upper 1e-9',*m.ticks(s,s/8))
T,_=alloc()
for q in (A(1)/4,A(1),A(4),A(16)):
 print('Q, ratio of running charge squared to soft',float(q),*m.ticks(z0/Z(common(T),q)))
def trial(n,N,M,Ps):
 refs={}
 for P in [0,*Ps]:
  D,V,f,df,ss,blocks,tr=m.match(n,N,M,P,False)
  H=D+V*s
  for adj in (0,1):
   g=f+df*(s*adj)
   for tag in (150,199):
    mass=A(tag)/100;E=(mass*mass+P*P).sqrt()
    b,d,l,u=m.direct(D,V*s,f,df*(s*adj),E)
    if not P:
     cost,res=m.solve(H,g,mass)
     refs[tag,adj]=cost,res,b,d,l,u
     print('rest',n,N,M,adj,tag,*m.ticks(cost,res))
     continue
    c,R,b0,d0,l0,u0=refs[tag,adj]
    if adj:
     for t,v in [(b,b0),(d,d0),(l,l0),(u,u0)]:m.ask(t,v,'1e-21')
    T=(4+A(P)*P).sqrt()
    e=m.pole_energy(H,g,c,True)
    y,r=m.solve(H,g,e)
    assert y.contains(c) and e<T
    S=(T-e)/(T-E);ratio=R/r
    print('pole',n,N,M,P,adj,tag,*m.ticks(e,S,ratio),*[int(abs(v-1)<A('.01')) for v in (S,ratio)],flush=True)
    assert all(abs(v-1)>A('.01') or abs(v-1)<A('.01') for v in (S,ratio))
trial(10,26,2,[1,2,3,4,5])
for n,N,M in [(6,14,2),(14,26,2),(10,26,4)]:trial(n,N,M,[4,5])
