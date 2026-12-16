"""Rigorous planning envelopes in the regulated model. Display rounded centers."""
from flint import arb as A,ctx
from itertools import product
import csv,sys
ctx.prec=180
pi=A.pi()
def f(y):return '%.10g'%float(y)
def lt(x,y):
    if x<y:return 1
    if x>y:return 0
    raise ArithmeticError((x,y))
def design(R,N,j,dfrac,T,k=3):
    L=A(R).log(); X=pi/k; S=(X/2).sin()
    E=(250*X/L).sqrt(); p=E/1000
    a=A(10)**j; w=a/500; d=a/dfrac; sig=w/A(6).sqrt()
    # mode (1-|z|²/w²)^2 on its disk, <r²>=w²/6, <k²>=20/(3w²)
    k0=(A(20)/3).sqrt()/w
    Ts=k0**2/(2*E); Tm=(N*k0)**2/(2*p)
    dur=100*N/p if T=='long' else A(T)
    drift=dur*N*k0/(p*w)
    def kick(g,Q):return 4*g*Q/d
    def work(g,Q,A1):
        s=kick(g,p); m=kick(g,Q)
        return s*(2*Q*A1).sqrt()+m*N*k0+(Q*s*s+p*m*m)/2
    def form(g,Q,A1):
        # uniform pulse, mean time T/2
        s=kick(g,p); m=kick(g,Q)
        return (dur*(s*(2*Q*A1).sqrt()+m*N*k0+Q*s*s+p*m*m)).sqrt()
    def fixed(g,Q,A1,n):
        return dur/2*(4*g*(n*p+N*Q)/d**2+4*g*(p*(2*Q*A1).sqrt()+Q*N*k0)/d+
                       (4*g/d)**2*Q*p*(Q+p))
    # worst total Q under B/E<=.5, g=.5. Half-angle ideal phase width
    Q=3*E/2; g=A(1)/2; A1=Q/100
    lam=4*g*Q*p
    c=lam*L/2
    # variance of differential log per mass, convolution and jitter
    alias=pi**2/(12*N*N)
    var=alias+4*sig**2/(N*d**2)
    b=(c*c+lam*lam*var).sqrt()
    assert b<pi/2
    # in A the optimal binary effect may cost twice the per-rail norm error.
    capA=b.sin()+2*form(g,Q,A1)
    # exact B uses the individual rail variances after free flight
    e2=lam**2*(alias+(sig**2+(dur*N*k0/p)**2)/(N*d**2))
    capB=c.sin()+2*e2
    cap=min(A(1),capA,capB)
    # visible source separately. Outer arm log from center at 2Ra;
    # each arm has finite offsets but conditional mean known up to bounded errors.
    # real translated wavefunctions, radial shift <=2w for every pair
    def arm(r):
        q=A(r)/(2*R)
        v=(q**(2*N))/(2*N*N*(1-q**(2*N)))
        lip=-(1-2*w/(r*a)).log()-(1-2*w/((2*R-r)*a)).log()
        return (v.sqrt()+lip)**2
    # linear phase correction has zero mean since isotropic and separated
    loss=(X/L)**2*(arm(1)+arm(R))/4
    eps=min(fixed(A(1),E,Ts,1),form(A(1),E,Ts))
    low=S-loss-2*eps
    cost=max(work(A(1),E,Ts),work(g,Q,A1))/(p+E)
    passKin=lt(max(Ts/E,Tm/p),A('.01'))
    passW=lt(cost,A('.01'))
    passSignal=lt(S-low,S/100)
    def rad(M):return (2*A(80).log()/M).sqrt()/A('.8')
    ok=[lt(cap+2*rad(10**m),low) for m in [4,6,8]]
    return [R,N,j,dfrac,T,k,*map(f,[E,p,dur,Ts/E,Tm/p,drift,cost,S,loss,eps,low,c.sin(),b.sin(),capA,capB,cap]),passKin,passW,passSignal,*ok,lt(cap+2*rad(10**6),low*A('.99'))]
def table():
    yield 'R N log10a a_over_d T pi_over_chi E p duration Ts_E Tm_p free_motion_w work_fraction S_ideal angular_loss norm_error S_lower ideal_rival impulsive_rival capA capB cap kinetic_ok work_ok within1pct exclude_1e4 exclude_1e6 exclude_1e8 exclude_1e6_visibility99'.split()
    for args in product([2,4,8,16,64],[1,2,4,8,16,64],[6,9,12,15,18],[100,20],[1000,100000,10000000,'long'],[3,6]):
        yield design(*args)
if __name__=='__main__':
    csv.writer(sys.stdout,lineterminator='\n').writerows(table())
