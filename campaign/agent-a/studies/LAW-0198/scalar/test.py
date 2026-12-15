"""Independent real and integer exclusions."""
from z3 import *
def test(name,domain,attack,expect=unsat):
    s=Solver()
    s.add(*domain,attack)
    r=s.check()
    print(name,r)
    assert r==expect
    if r==sat:print(s.model())
x,y,p,u,v=Reals("T0 E0 p2 u v")
test("positive shell cannot grow",[x>y,y>0,p>=0,u>0,v>0,u*u==x*x+p,v*v==y*y+p],u-v>x-y)
test("unequal shell counterexample",[x==2,y==1,p==1,u==3,v==1],u-v>x-y,sat)
b,d,z=Reals("binding split contact")
# G(B)=1/4 [1/B+2/(B+2d)+1/(B+4d)].
# H(z)=1/2 [1/z+1/(z+2d)].
G=(b+2*d)*(b+4*d)+2*b*(b+4*d)+b*(b+2*d)
def f(t):return 4*(t+d)*b*(b+2*d)*(b+4*d)-G*t*(t+2*d)
test("instant contact rises",[b>0,d>0],f(b)<=0)
test("instant contact below twice",[b>0,d>0],f(2*b)>=0)
test("positive solution unique bracket",[b>0,d>0,z>0,f(z)==0],Or(z<=b,z>=2*b))
for line in open("twist.log").readlines()[1:]:
    sea,V,C,E,l,r=map(int,line.split())
    row,=[list(map(int,w.split())) for w in open("verified.log").readlines()[1:] if w.startswith(str(sea)+" 2 6250000 ")]
    _,_,_,_,v,c,e,w,g,f,_=row
    B0,B2,Bt=Ints("B0 B2 Bt")
    test("twist sign and sensitivity "+str(sea),[Bt>=l,Bt<=r,Abs(B0-(2*c-e-v))<=20,Abs(B2-(c+g-f-v))<=20],
         Or(10*Bt>=9*B2,Bt<=B0 if sea else Bt>=B0))
