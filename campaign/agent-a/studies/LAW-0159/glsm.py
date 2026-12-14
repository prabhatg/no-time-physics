"""Gauge and auxiliary charge checks only, no path-integral inference."""
import z3 as z
from itertools import product
# (multiplicity, gauge vector, auxiliary charge)
x=(1,0); y=(0,1); D=(1,1)
ch=[(3,x,1),(3,y,1),(1,(-1,-1),0),(1,(-2,-2),0),(4,(-1,-1),0),(1,(4,4),0)]
fe=[(3,x,1),(3,y,1),(6,(0,0),1),(1,(-3,-3),0),(1,(-4,-4),0)]
def weighted(fields,f):return sum(m*f(v,c) for m,v,c in fields)
for i in range(2):
 assert weighted(ch,lambda v,c:v[i])==0
 assert weighted(ch,lambda v,c:c*v[i])==weighted(fe,lambda v,c:c*v[i])==3
for i,j in product(range(2),repeat=2):
 a,b=[weighted(fields,lambda v,c:v[i]*v[j]) for fields in (ch,fe)]
 print('gauge',i,j,a,b)
 assert a==b
def unsat(name,*args):
 s=z.Solver();s.add(*args);res=s.check()
 print(name,res)
 assert res==z.unsat
a,b,e,j,l,k,h,S=z.Ints('a b e j l k h S')
deg=[a>=0,b>=0,a+b>0]
unsat('spectator different charge',3-3-4+S==0,S!=4)
unsat('hidden scalar O(-1-dx-dy) sections',*deg,-1-a-b>=0)
unsat('measure surplus not six',*deg,3*(a+1)+3*(b+1)-3*a-3*b!=6)
unsat('holomorphic vertices remove surplus',*deg,e>=0,j>=0,l>=0,k>=0,h>=0,
  3*(a+1)+3*(b+1)-3*a-3*b+e+3*j+2*l+4*k+6*h==0)
unsat('mixed graph pole removed by visible first order only',k==2,e==1,k-e<=0)
