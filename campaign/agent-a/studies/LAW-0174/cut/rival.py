from flint import arb as A,ctx
import z3
ctx.prec=600
D=1<<53
c=4/A(6).sqrt()
r=c/(2*A.pi())
x=1/r
a,b,p,q=1,0,0,1
# first convergent >10^22, initial [0]
m=1
while q<=10**22:
    h=int(x.floor().unique_fmpz())
    p,a=a+h*p,p
    q,b=b+h*q,q
    x=1/(x-h)
    m+=1
eps=c*q-2*p*A.pi()
bound=1-(16*(D-1)*eps)**2/2
assert bound>A('.99')
assert A(D).log()>20*A.pi()/A(3).sqrt()
print("D, logD",D,A(D).log().str(12))
print("first convergent beyond 10^22",m,p,q)
print("angle error, visibility lower bound, mean occupation",eps.str(12),bound.str(18),q*(D-1)//2,"+ 0.5")
print("paired mean quanta",5*(D-1))
i,j=z3.Ints('i j')
for label,conds,expect in [
    ('paired cancellation',[i>=0,j==9*i,j-9*i!=0],z3.unsat),
    ('nonvacuum with common slope',[i>0,j==9*i,j-9*i==0],z3.sat),
    ('independent slopes',[i>0,j==9*i,j==0],z3.unsat),
    ('half turn pairs',[i>=0,(9*(2*i+1)-9*(2*i))%2!=1],z3.unsat)
]:
    s=z3.Solver()
    s.add(*conds)
    print(label,s.check())
    assert s.check()==expect
# Signed integrated moments, all layer occupations depend only on n.
u,v,w,t=z3.Reals('u v w t')
a,b,g,h=u,-9*v,16*w,-8*t
for label,fail in [('common layer occupation',z3.Or(u!=v,v!=w,w!=t)),('integrated Newton budget',z3.And(1+2*u==1,u+v+w+t>0))]:
    s=z3.Solver()
    s.add(16*a+8*b+6*g+5*h==0,a+b+g+h==0,16*a+24*b+30*g+35*h==0,fail)
    print(label,s.check())
    assert s.check()==z3.unsat
