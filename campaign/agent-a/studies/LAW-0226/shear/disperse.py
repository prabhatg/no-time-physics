from fractions import Fraction as R
from math import factorial
from flint import arb as A, ctx
import z3
ctx.prec=176
def coefficient(n):
    beta=R(factorial(n)**2,factorial(2*n+1))
    vals=zip((64,0,84,0,2),(0,64,0,11,0),(R(2)**j for j in [-1,0,1,2,3]))
    return (-1)**n*beta*sum((s+d*(2*n+1))*u**(1-n) for s,d,u in vals)/(n*(n-1)*(2*n+3))
B=8*A(2).log()/3
def benchmark(q):
    # Tail after n=80 is enclosed by the next alternating term at both arguments.
    def R0(x):
        a=sum(coefficient(n)*x**n for n in range(2,81))
        b=a+coefficient(81)*x**81
        return A(str(a)).union(A(str(b)))
    return (R0(4*q)-4*R0(q))/B
p=benchmark(R(1,4))
p3=benchmark(R(1,16))
print('five-mass p(.5) and p(.25)',p.str(14),p3.str(14))
assert abs(p-A('.44392331348'))<A('1e-10') and p3<A('.05')
def endpoint(p):
    s=((9+48/p).sqrt()-5)/8
    return s,p*(s+1)/(16*s+1)
for f in ['.99','1','1.01']:
    x=p*A(f)
    t,y=endpoint(x)
    print('factor, atom, sharp floor, floor/third',f,t.str(13),y.str(13),(y/p3).str(13))
    assert y>A('1.01')*p3
def no(tag,*conditions):
    sol=z3.SolverFor('QF_NRA')
    sol.add(*conditions)
    ans=sol.check()
    print(tag,ans)
    assert ans==z3.unsat
s,q,g,x,b,t,w,p0,d,y=z3.Reals('s q g x b t w p0 d y')
no('paired mediator sign',q>0,g>=0,s>0,-4*g*q/(4*q+s)+4*g*q/(q+s)<0)
no('spectral identity',q>0,s>0,s/(s+4*q)-4*s/(s+q)+3!=12*q*q/((s+4*q)*(s+q)))
no('successive ratio',s>=0,(4*s*s+5*s+1)!=(s+1)*(4*s+1))
def ratio(z):return (z+1)/(16*z+1)
no('tangent of r',s>=0,t>=0,ratio(s)<ratio(t)-15*(s-t)/(16*t+1)**2)
no('quadratic convexity',s>=0,t>=0,4*s*s+5*s+1<4*t*t+5*t+1+(8*t+5)*(s-t))
no('third moment impossibility',p0>=z3.RealVal('.439'),t>=0,p0*(4*t*t+5*t+1)<=3,y*(16*t+1)>=p0*(1+t),y<=z3.RealVal('.051'))
no('single mediator decomposition',q>0,g>0,s>0,b>0,1/(q*(b+g*s/(q+s)))!=1/(q*(b+g))+g/(b*(b+g)*(q+s*(b+g)/b)))
no('single atom stiff contact',q>0,s>0,b>0,1/(q*b*s/(q+s))!=1/(b*q)+1/(b*s))
