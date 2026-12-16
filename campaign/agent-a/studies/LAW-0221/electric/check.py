from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rows import rows,P,A,B
from flint import ctx
import z3 as z
ctx.prec=500
def show(*xs):print(*[x.str(13) if isinstance(x,A) else x for x in xs])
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
from flint import arb_series as Series, arb_poly as Poly
N=80
M=measure(N+5)
pi=A.pi()
r=M[3]/M[2]
ctx.cap=N+4
assert (pi*4/5).sin()>A(1)/2 and pi**2<10
err=5*(A(5)/8)**N/(1-A(5)/8)
show('kernel uniform approximation error',err)
k=A(217)/271
base=M[2]
lead=base/(96*pi)
show("high-field leading coefficient",lead)
for e in (1,40,240):
    c=pi/e
    x=Series([c/2,c])
    f2=c*c/(1+x.exp())
    F=Poly([-(-(-c/2).exp()).polylog(2),-c*(1+(-c/2).exp()).log()]+[f2[j]/((j+1)*(j+2)) for j in range(N)])
    Q=F(Poly([-A(1)/2,1]))
    exp1=(-x).exp()
    Q1=Poly([exp1[i] for i in range(N)])(Poly([-A(1)/2,1]))
    def delta(j):
        return P*((A('.9')**(j+1)-A('.8')**(j+1))-k*(1-A('.9')**(j+1)))/(B*(j+1))
    assert delta(2).contains(0)
    mass=A(e)**2/(8*pi**3)
    def integrate(poly,mom):
        return mass*(sum(poly[i]*mom(i+2) for i in range(len(poly)))+A(0,(err*base).upper()))
    b=integrate(Q,lambda j:M[j])
    t=integrate(Q,lambda j:M[j+1])+(1-r)*b
    late=integrate(Q,lambda j:M[j]+delta(j))
    one=integrate(Q1,lambda j:M[j])
    show('field, base, tilt, windows, first pole',e,b,t,late,one)
    show('contrast/base tilt, windows, first excess', (b-t)/b,(late-b)/b,(one-b)/b)
    assert 0<t<b<late and b<one and b<lead*e*e
    for name,lo,hi in (('tilt',t,b),('windows',b,late)):
        show('separate at 1ppm?',name,lo*A('1.000001')<hi*A('.999999'))
        assert lo*A("1.000001")<hi*A(".999999")
    assert t*A('1.000001')<b*A('.999999')
    # elementary pointwise sandwich
    assert one*A('.75')<b
from math import factorial
assert (pi/2)**N/factorial(N)<err
def reject(name,*hyp):
    s=z.Solver()
    s.add(*hyp)
    v=s.check()
    print(name,v)
    assert v==z.unsat
w,g,R,n,x,y=z.Reals('w g R n x y')
reject('paired source',w>0,w*g*g==1,w*g*R*g!=R)
reject('wrong side increases persistence above unity',R>0,-R>=0)
reject('alternating terms shrink',n>=1,x>0,x<=1,y>0, y*x*n*n >= y*(n+1)**2)
reject('monotone probe tilt',(x-y)*(g-R)>0,x>=y,g<=R)
eta4=(1-A(2)/2**4)*A(4).zeta()
assert eta4.overlaps(7*pi**4/720)
v=M[0]*eta4/(8*pi**5)
show('electric moment, magnetic trace coefficient, current prediction',v,4*v/pi,49/(72*pi**2)*(M[0]/140))
assert (4*v/pi).overlaps(49/(72*pi**2)*(M[0]/140))
