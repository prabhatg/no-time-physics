"""Partner challenge. Conditional Arb inequalities, algebraic identities and SMT controls."""
from flint import arb as a, ctx
from sympy import symbols, expand, Matrix, trace
from z3 import Reals, SolverFor, unsat, sat
ctx.prec=144
pi=a.pi()
M=a('2.435e18')
G=a(1555850)
m=a(1100)
b=a('.017554')
H2=G**4/(3*M**2)
T=3*b*H2
f=(M*a('.938272')).sqrt()
g=m/f
def tab(tag,*x):
    print(tag,*[f'{float(i):.10g}' for i in x])
# Noncommuting real two-flavor stress, non-diagonal holomorphic soft mass
x,u=symbols('x u')
def mat(name):
    return Matrix(2,2,symbols(name+'0:4'))
A,B,b0,b1=map(mat,['a','d','c','e'])
K,L=mat('k'),mat('l')
K,L=K+K.T,L+L.T
F=A+x*B
D=b0+x*b1
S=(F.T*F+K).row_join(D.T).col_join(D.row_join(F*F.T+L))
lhs=expand(trace(S*S)-2*trace((F.T*F)**2)).coeff(x,2)
rhs=2*trace(K*B.T*B+L*B*B.T+b1.T*b1)
assert expand(lhs-rhs)==0
assert expand(8*u*(1-u)+2*(1-2*u)**2)==2
print('symbolic 2x2 soft trace and paired polarization passed')
tab('f g H2 T',f,g,H2,T)
floor=4*pi*pi*T/(2*g*g)
soft=floor.sqrt()
dh=floor/((m*m+floor).sqrt()+m)
tab('common Delta_limit sqrt_Delta max_gap_GeV gap_keV',floor,soft,dh,1e6*dh)
assert floor<a('.65') and dh<a('.00030')
def lograte(delta):
    return 2*g*g*delta/(4*pi*pi*H2)
for delta in [H2,floor,a(1),a(100)**2,a(1000)**2]:
    tab('Delta abs_dC_dlogmu2/H2',delta,lograte(delta))
# Positive constant soft mass, no B-term or electroweak splitting
temp=a(41)
ratio=lambda gap: (1+gap/m)**a('1.5')*(-gap/temp).exp()
tab('equilibrium_ratio_at_log_cap',ratio(dh))
assert ratio(dh)>a('.99999')
lo,hi=a(0),a(500)
for i in range(60):
    mid=(lo+hi)/2
    if ratio(mid)>a('.01'):lo=mid
    else:hi=mid
assert ratio(lo)>a('.01')>ratio(hi)
tab('gap_for_1pct_Delta_required_lograte_over_T',hi,lo*(2*m+lo),lograte(lo*(2*m+lo))/(3*b))
# Origin eigenvalues with the inflaton as breaking field
split=a(2).sqrt()*g*G**2
tab('Fmix_GeV2_min_soft_GeV_min_rate_over_T_max_Fphi_fraction',split,split.sqrt(),split/floor,floor/split)
assert split/floor>3e6
# Differential portals. UV finite coefficients not determined.
tab('Kahler_abs_1_minus_k_max',b)
for d in [a('10e6'),a(37123000)]:
    q=a('.36')**2/(16*pi**2)
    delta=q**2*(G**2/d)**2/3
    tab('D2 F_over_D2sq gauge_soft_GeV gauge_rate_over_T max_abs_kappa',d,G**2/d**2,delta.sqrt(),delta/floor,(floor/delta).sqrt())
    assert G**2/d**2<a('.025') and delta>floor
# Auxiliary no-go on already reduced inequalities. Rational relaxations.
r,n,ell,h,z=Reals('r n ell h z')
def check(name,exp,*constraints):
    s=SolverFor('QF_NRA')
    s.add(*constraints)
    got=s.check()
    assert got==exp
    print(name,got)
check('positive_floor_log',unsat,r>=1,n>=1,ell>=0,r*n+ell<=0.65)
check('direct_F_and_stable',unsat,r>=0,r<=0.65,z>=2400000,r>=z)
check('growth_at_vacuum',sat,r>=0,r<=0.65,h<=1,h>=0,r+h*1100**2>=500000)
check('zero_soft',sat,r==0,n>=1,ell>=0,r*n+ell==0)
# Gauge step comparison; U(1) in SU(5) normalization.
base=[a(59),a('29.57'),a('8.47')]
sm=[a(41)/10,-a(19)/6,-a(7)]
susy=[a(33)/5,a(1),-a(3)]
D=[a(2)/5,0,1]
Q=[a(1)/5,3,2]
L=[a(3)/5,1,0]
for mass in [None,10000000,37123000]:
    transitions=[] if mass is None else [(1100,L),(45000,D),(45000,Q),(mass,D)]
    def inv(E):
        out=[]
        for j in range(3):
            bsum=sm[j]*(a(1000)/a('91.19')).log()+susy[j]*(E/1000).log()
            for cut,db in transitions:
                if E>cut:
                    bsum+=db[j]*(E/cut).log()
            out.append(base[j]-bsum/(2*pi))
        return out
    x1,x2,x3=inv(M)
    y1,y2,y3=inv(a('6.55e15'))
    tab('D2_or_0_MSSM x123_at_M x1minus2_at_6.55e15',mass or 0,x1,x2,x3,y1-y2)
    if mass:
        assert x1>x2 and x2<5
        cap=M*(2*pi*(x2-5)/5).exp()
        q1,q2,q3=inv(cap)
        assert q1-q2>8 and q3>5 and q2.contains(a(5))
        tab("x2_5_cap_x1minus2_x3",cap,q1-q2,q3)
    else:
        assert x1<x2 and min(x1,x2,x3)>5
# Exploratory completion by U E + an extra L. One-loop match vs gauge-only two-loop.
import numpy as np
from scipy.integrate import solve_ivp
from math import pi as p, log, exp
def flow(m2,complete,loops,tol):
    x=np.array([59,29.57,8.47])-np.array([4.1,-19/6,-7])*log(1000/91.19)/(2*p)
    b=np.array([6.6,1.,-3.])
    B=np.array([[199/25,27/5,88/5],[9/5,25,24],[11/5,9,14.]])
    def rhs(t,y):
        return -b/(2*p)-(loops-1)*B@(1/y)/(8*p*p)
    def cap(t,y):return min(y)-5
    def hit(t,y):return y[0]-y[1]
    cap.terminal=hit.terminal=True
    start=log(1000)
    for end,reps in [(1100,[(1,2,-.5)]),(45000,[(3,2,1/6),(3,1,-1/3)]+([(3,1,2/3),(1,1,1)] if complete else [])),(m2,[(3,1,-1/3)]+([(1,2,-.5)] if complete else [])),(2.435e18,[])]:
        s=solve_ivp(rhs,(start,log(end)),x,events=[cap,hit],rtol=tol,atol=tol/10,method='DOP853')
        assert s.success
        x=s.y[:,-1]
        if s.status==1:
            return np.r_[int(bool(len(s.t_events[1]))),exp(s.t[-1]),x]
        start=log(end)
        for d3,d2,Y in reps:
            c=np.array([.6*Y**2,(d2**2-1)/4,4/3 if d3==3 else 0])
            n=2*d2*d3*c/np.array([1,3,8])
            b+=n
            B+=4*np.outer(n,c)+np.diag(2*n*np.array([0,2,3]))
    raise RuntimeError('no event')
print('D2 completed loops hit_before_cap scale x1 x2 x3')
for d in [10000000,37123000]:
    for complete in [0,1]:
        for loops in [1,2]:
            z=flow(d,complete,loops,2e-12)
            assert np.allclose(z,flow(d,complete,loops,1e-10),rtol=1e-7)
            tab(str(d),complete,loops,*z)
