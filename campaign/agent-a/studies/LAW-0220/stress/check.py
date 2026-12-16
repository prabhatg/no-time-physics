from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rows import rows,P,A,B
from flint import ctx
import z3
ctx.prec=440
def out(tag,*vals): print(tag,*[v.str(13) for v in vals])
def measure(n):
    m=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        assert 0<a<U<1 and h==0
        C=2*H
        D=2*(H-y)
        for k in range(n+1):
            m[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [v/B for v in m]
m0,m1,m2,m3,m4=measure(4)
r=m3/m2
diff=m4-r*m3
d=1/(8*A.pi()**2)
out('M0 to M4',m0,m1,m2,m3,m4)
out('r, variance mass',r,diff)
assert 0<r<1 and diff>0
out('weak coefficients',7*d*m0/180,7*d*((1-r)*m0+m1)/180)
out('universal strong coefficient under fixed M2',d*m2/6)
def h(x):
    if x==0: return A(1)/6
    return (1-x/x.sinh())/x**2
for b in [40,240]:
    v=A(b)
    # Lower bound on derivative magnitude using h's monotonicity.
    n=32
    N=16*b*n
    last=h(0)
    D=A(0)
    J=A(0)
    for j in range(1,N+1):
        a=A(j-1)/n
        c=A(j)/n
        z=h(c)
        assert 0<z<last
        D+=a*(-c/v).exp()*(last-z)
        J+=z*((-a/v).exp()-(-c/v).exp())*v
        last=z
    out('b, derivative lower bound, I(1/b) lower bound, upper log(2)',v,D,J,A(2).log())
    assert 0<D<J<A(2).log()
    for name,w in [('base',m3),('tilt',m3+diff)]:
        lo=d*v**2*(m2/6-w*A(2).log()/v)
        hi=d*v**2*(m2/6-w*J/v)
        out(name+' stress lower and upper',lo,hi)
        assert 0<lo<hi
    out('base minus tilt lower and upper',d*v*D*diff, d*v*A(2).log()*diff)
def reject(label,*args):
    s=z3.Solver()
    s.add(*args)
    assert s.check()==z3.unsat
    print(label,'unsat')
t,u,p,q,H,F,G,e,g,b=z3.Reals('t u p q H F G e g b')
reject('free probe reweighting',0<p,p<1,t>=0,t<=1,(1+t-p)*q==1,(1+t-p)*q*F!=F)
reject('trace quadratic subtraction',4*(e+g*b*b)-2*b*(F+2*g*b)!=4*e-2*b*F)
reject('variance ordering',t>=p, F-H<=-q*(t-p),(t-p)*(F-H)>-q*(t-p)**2)
assert A('.0004925') < 7*d*m0/180 and 7*d*((1-r)*m0+m1)/180 < A('.000221')
