from scan import A,pi,pr
import z3
h=4/A(6).sqrt()
M=16*h
C=8*pi*M
z=A(4096)
assert C<z*z*h/2 and 10*C<z*h*h
pr('4D h, coefficient cap, cone constant, q, lower and upper on H^2',h,M,C,z,h*h/4,5*C/(2*z))
q,t,y=z3.Reals('q t y')
s=z3.Solver()
s.add(q>0,t>0,y>0,q*t/(q+t)!=t-t*t/(q+t))
print('massive pole subtraction',s.check())
assert s.check()==z3.unsat
for q in [A('0.1'),A(1),A(16),A(4096)]:
 x=q/2
 f=1+x*x.exp()*(-x).ei()
 g=1+q*q.exp()*(-q).ei()
 assert 2*g-f>=f*f/2
 pr('2D q, X, H, Jensen slack',q,f,q*f,2*g-f-f*f/2)
