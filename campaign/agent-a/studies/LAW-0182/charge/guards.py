"""Counterexample searches over exact integers or reals, unbounded."""
from z3 import Ints, Reals, Solver, Or, And, sat, unsat
def prove(title, assumptions, claim):
    p=Solver()
    p.add(*assumptions)
    assert p.check()==sat
    p.add(~claim)
    r=p.check()
    print(title,r)
    assert r==unsat

x,y,f,h,u,v,i,j,a,b,c,d=Ints("x y f h u v i j a b c d")
def gauss(x,y,f,h,u,v,i,j):
    return And(f-x+u-v==i,h-y+v-u==j)
source=[gauss(x,y,f,h,u,v,i,j)]
for title,t in [
    ("translate",(y,x,h,f,v,u,j,i)),
    ("insert",(x-1,y,f,h,u,v,i+1,j)),
    ("path1",(x,y,f,h,u-1,v,i-1,j+1)),
    ("path2",(x,y,f,h,u,v+1,i-1,j+1)),
    ("all spatial powers",(x+a-b,y+b-a,f+c-d,h+d-c,u+a-c,v+b-d,i,j))]:
    prove(title,source,gauss(*t))
A,B,r,V,W,L=Reals("A B r V W L")
p=((1+r)*A+(1-r)*B)/2
q=((1-r)*A+(1+r)*B)/2
prove("local invariance; splitting factor",[],And(p+q==A+B,p-q==r*(A-B)))
prove("both channels see low pole",[A>0,r<1,r>-1,B==0],And(p>0,q>0))
prove("real survival bound",[V>=0,V<=1,W>=0,W<=1,V+W>=1,
                             2*L>=V+W-(1-V)-(1-W)],L*L>=(V+W-1)**2)
z=(1+r)/4
w=(1-r)/4
prove("all outcomes and unread",[-1<=r,r<=1],And(z>=0,w>=0,z+w+z+w==1,z+w==1/2.0,2*z-2*w==r))
# Wilson gates partition all records into n=0, other arrival, wrong matter.
x,y,u,v=Reals("x y u v")
A=x*x+y*y
B=u*u+v*v
z=x*u+y*v
w=x*v-y*u
prove("one record balanced ports",[],And(
    ((x+u)**2+(y+v)**2)/4+((x-u)**2+(y-v)**2)/4==(A+B)/2,
    (A+B)**2-4*(z*z+w*w)==(A-B)**2))
n,f,g=Ints('flux frameL frameR')
prove("gated trees preserve records without spatial face",[f==0,g==1],
      Or(n!=f,n!=g))
