from math import sqrt,exp,pi
from scipy.integrate import solve_ivp
from z3 import Reals, SolverFor, unsat
U,L,a,v=Reals('U L a v')
def test(label,terms):
    s=SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*terms)
    r=s.check()
    print(label,r)
    assert r==unsat
small=[U>0,U<=.02,L>=0,L<=.2*U]
test("trial_constraint",small+[(1-L)*(1.2*U)**2-1.2*U*L<=U**2+L*L/4])
test("coercivity",small+[1.5*1.2*U+L/2>.05])
test("rate",small+[3*1.2*U+1.5*L>4.2*.95*U])
test("bootstrap",[a>0,a<=.02,1.4*a>.03])
test("lower_yield",[a>0,a<=.02,(1-2*a*a)*(1-2.8*a)<.94])
def out(*x):print(*(f'{u:.9g}' for u in x))
g=106.75
M=2.435e27
ref=.4374642961
def trial(m,T):
    int_mass=m*.001
    u=sqrt(g*pi*pi/90)*T*T/(M*int_mass)
    assert u<.02
    def ode(N,z):
        y,v=z
        r=u*u*exp(-4*N)
        h=(sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
        return v/h,-y/h-3*v
    def ratio(N,y,v):
        r=u*u*exp(-4*N)
        h=(sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
        return exp(3*N)*(y*y+v*v+3*h*y*v-.5*y**3)/(16*u**4*(1-2*u*u))
    def end(step):
        trace=solve_ivp(ode,(0,.6),[4*u*u,0],method='DOP853',rtol=1e-10,atol=1e-17,max_step=step)
        assert trace.success
        return ratio(.6,*trace.y[:,-1])
    e1,e2=end(.001),end(.0005)
    lower=.94*3*T*u*u/ref
    assert lower>1.e6 and exp(-2.8*u)<e1<exp(2.8*u) and abs(e1-e2)<1.e-6
    assert ode(0,[0,0])==(0,0)
    out(m,T/1.e9,u,lower,e1,e2)
print("m T_GeV u minY_over_target QsqRatio coarse fine")
for m in [5.43157422,20.]:
    for T in [170e9,250e9]:trial(m,T)
