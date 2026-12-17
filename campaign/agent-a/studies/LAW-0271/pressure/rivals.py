from flint import arb as A,ctx
from z3 import Reals,SolverFor,Or,unsat
ctx.prec=144
def row(k,*xs):print(k,*[x.str(10) for x in xs])
# X = x + (d-x)(1-u)^2, u = rho/rho_i
x,d,u=Reals('x d u')
X=x+(d-x)*(1-u)**2
cs3=1-X+2*(d-x)*u*(1-u)
for name,bad in [('pressure_or_sound_speed',Or(X<0,X>1,cs3<0,cs3>3)),('initial_matching',Or(X!=x,cs3!=1-x))]:
    s=SolverFor('QF_NRA')
    s.add(x>=0,x<=.2,u>=0,u<=1,d>=0,d<=1,bad)
    if name=='initial_matching':s.add(u==1)
    a=s.check()
    print(name,a)
    assert a==unsat

L=A(50000000).log()
p=A(2).log()/12
smax=A('.1874414')
for pre in [A(0),p]:
    for correction in [A(0),A('.021909')]:
        budget=smax-pre+correction
        row('pre_correction_mean_trace_ceiling',pre,correction,4*budget/(L/4+budget))
x0=A('.129654')
n=8192
def limits(xf):
    def f(i):
        v=x0+(xf-x0)*(1-(-L*i/n).exp())**2
        return v/(4*(4-v))
    a,b=f(0),f(n)
    y=sum(f(i) for i in range(1,n))
    if a>b:a,b=b,a
    return (y+a)*L/n,(y+b)*L/n
for j,d in enumerate((A(0),x0,A('.4'))):
    a,b=limits(d)
    row('terminal_parameter_delay_low_high_plus_dust_low_high',d,a,b,a+p,b+p)
    if j==1:assert b<smax and a+p>smax
    elif j==0:assert b+p<smax
    else:assert a>smax+A('.021909')
