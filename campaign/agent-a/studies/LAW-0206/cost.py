from line import *
from z3 import *
p,r=Reals('p r')
s=SolverFor('QF_NRA');s.add(r>=0,r<=1,p*(1+r)==r,Or(p<0,p>1/2,r*(1-p)!=p))
assert s.check()==unsat
print('ratio and passivity unsat')
q=A(4);h=A(16);b=A(256)
# ∫ K(x)x^(3/2) equals truncated stress for zero mass
def finite(m):return (Db(m,q,b)-Db(m,h,b))/(h-q)
unit=[(A(0),A(1))]
U=finite(unit)
m=spectrum()
W=sum(w for t,w in m)
a=stress(m,q,h)[0]
# Universal worst case missing signal + finite censoring
tail=35*W/(8*b**2)
assert 0<a-finite(m)<tail
bias=tail+U*W/4096
slack=(a/100-bias)/(U*W)
assert slack>0
# E[min(N,12)^2] ≤ E[Geom(1/2)^2]=3. Bernstein.
n=int(((6+8*slack)*A(40).log()/slack**2).ceil().unique_fmpz())
assert 2*(-n*slack**2/(6+8*slack)).exp()<A('.05')
show('A, U, tail, bias, slack',a,U,tail,bias,slack)
print('runs, maximum shots, max initial excitation work',n,12*n,16*12*n)
# high unobserved positive vector at gap 17
u=[(A(17)**2,A(16))]
assert finite(u)==0
show('invisible high line, increments to D and A relative to model',D(u,q)/D(m,q),stress(u,q,h)[0]/a)
# Additional finite observation window after excluding dark subthreshold trials
p=2*(-n*slack**2/(6+8*slack)).exp()
rate=e2*W/(2400*pi)
timeout=12*n*(-510000*rate).exp()
assert p+timeout<A('.05')
show('sampling, timeout, total failure bound',p,timeout,p+timeout)
