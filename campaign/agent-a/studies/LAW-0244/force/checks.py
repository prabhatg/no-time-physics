"""Exact polynomial statements. Coordinates dimensionless in whitened units."""
from z3 import Reals,SolverFor,sat,unsat
a,b,c,x,y,z,t,w,p,q=Reals('a b c x y z t w p q')
def test(label,wanted,*eqs):
    s=SolverFor("QF_NRA")
    s.set(timeout=5000)
    s.add(*eqs)
    v=s.check()
    print(label,v)
    assert v==wanted
cross=(a*y-b*x)**2+(b*z-c*y)**2+(a*z-c*x)**2
test('shared shift cannot remove independent shape',unsat,a==t*x,b==t*y,c==t*z,cross>0)
test('one-channel concealment',sat,a==3,x==2,t*x==a,t==3/2)
test('matched three-channel concealment',sat,x==2,y==3,z==4,t==2,a==4,b==6,c==8,a==x*t,b==y*t,c==z*t)
test('third-channel control',unsat,x==2,y==3,z==4,a==4,b==6,c==9,a==x*t,b==y*t,c==z*t)
test('two free shapes still leave a control',unsat,4==2*t+w,6==3*t+w,9==4*t+w)
test('harmonic-dependent contamination',sat,4==2*t+w,6==3*t+p,9==4*t+q,t==2,w==0,p==0,q==1)
test('opposite offsets mimic curvature at second order',unsat,(a+t*b+c*t*t)+(a-t*b+c*t*t)!=2*a+2*c*t*t)
test('nonnegative precision saturation',unsat,p>0,q>0,x>0,(1+x*p*p)*q==p*p,x*q>=1)
