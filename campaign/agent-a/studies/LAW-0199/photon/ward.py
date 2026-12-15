from flint import arb as A, ctx
from z3 import *
ctx.prec=160
x,y,z,u,v,w=Reals('x y z u v w')
s=SolverFor("QF_NRA")
s.add(x*u+y*v+z*w==0,(y*w-z*v)**2+(z*u-x*w)**2+(x*v-y*u)**2!=(x*x+y*y+z*z)*(u*u+v*v+w*w))
assert s.check()==unsat
print('curl norm',s.check())
edge=A(7).acosh()**2/4
print('edge',edge.str(14))
assert A('1.73437')<edge<A('1.73439')
for W in (8,12,16):
 L=W*48;a=2*A.pi()/W
 def m(i):return min(i%L,L-i%L)
 k=[2*(A.pi()*i/L).sin()/a for i in range(L)]
 e=[(3*(2+a.cosh())/(2+(2*A.pi()*i/L).cos())-2).acosh()/a for i in range(L)]
 found=False
 for j in range(1,L//2+1):
  for i in range(L):
   if e[i]-e[m(i-j)]>(k[j]**2+k[1]**2).sqrt():
    assert e[i]>e[m(i-j)] and k[1]>0
    print(W,'free emission open',i,m(i-j),j)
    found=True;break
  if found:break
 assert found==(W>8)
 if W==8:
  for j in range(1,L//2+1):
   for i in range(L):assert e[i]-e[m(i-j)]<k[j]*9919/10000
  print(W,'stable free differences including c=.9919')
