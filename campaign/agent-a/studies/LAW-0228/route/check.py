from fractions import Fraction as Q
import z3 as z
from flint import arb as R,ctx
ctx.prec=180
h=Q(1,1000); b=Q(1,400)
def v(t):return R(t.numerator)/t.denominator if isinstance(t,Q) else R(t)
def sh(x):return '%.9g'%float(x)
def test(title,case,expected=z.unsat):
    s=z.SolverFor('QF_NRA'); s.add(*case); r=s.check()
    print(title,r)
    assert r==expected
    if r==z.sat:print(s.model())
x,y,k,l,u,t,p,q,f=z.Reals('x y k l u t p q f')
test('null free flight', [p>0,2*p*q==k*k+l*l,
    (p*x+u*k)**2+(p*y+u*l)**2!=p*(p*(x*x+y*y)+2*u*(x*k+y*l)+2*u*u*q)])
test('causal ray segment',[t>=0,p>0,2*p*q>=k*k+l*l, t*t*(k*k+l*l)>2*t*p*t*q])
test('joint staging',[x<=1+b,y>=2-b,2*((x-t)**2+(y-t)**2)<(1-2*b)**2])
test('compensation',[p>0,q>0,2*k==p,2*l==-p,8*p*q*f==4*q*k*k+4*p*l*l,8*q*f!=p*(p+q)])
test('closed return with positive conjugate power',[u>0,q>0,2*u*k+2*u*u*q==0,k+2*u*q==k])
test('same start incompatible distinct final moments',[f==x+2*u*k+2*u*u*q,t==x+2*u*k+2*u*u*q,t>f])
test('unseen arm restores common second moment',[p==2,q==Q(1,20),k==p/2,l==-p/2,
 p*(1.5+k/p)**2+q*(1.5+l/q)**2==p*(1.5-k/p)**2+q*(1.5-l/q)**2],z.sat)
eps=Q(4972,10**6)
def moment(paths):
    return tuple(sum((1+s*h)*(r+s*b)**2 for r in paths) for s in (-1,1))
def gap(p1,p2):
    m=moment(p1);n=moment(p2);g=n[0]-m[1]
    # Even if the target packet supports fail on probability eps in either hypothesis,
    # assume a hard overall radial cutoff on all runs and bounded total flux.
    gprob=(1-eps)*g-eps*2*(1+h)*17**2
    print('gap',p1,p2,*map(sh,[*m,*n,g,g/17**2,gprob]))
for r in (1,2):gap([r,r],[r,16])
gap([1,1],[2,2]);gap([1,16],[2,16])
def paired(m):return m*(1-h)*(1-2*b)**2/8
cross=(1-h)*(15-2*b)**2/8
print('staging floors active, pair, common devices',*map(sh,[paired(1),paired(2),cross]))
# supply budgets at each cut. normalized A=U integral(Pminus) / (a² p)
for cost in (Q(16,100),Q(30,100),Q(6),Q(128)):
    for U in [10,100,1000]:
        print('screen A U Pminus/p, floors not excluded: single/pair/common',cost,U,sh(cost/U**2),cost>=paired(1),cost>=paired(2),cost>=cross)
print('positive bend m c A, compensator inner/outer x, max transverse slopes for U=10/100/1000')
for m in (1,2):
    for c in map(Q,['.002','.01','.05','.1','1']):
        cost=m*(1+m/c)/8
        for s in [-1,1]:
            P=s*m*Q(1,2)
            T=Q(3,2)
            X=T+P/m; Y=T-P/c
            assert m*X+c*Y==(m+c)*T
            assert m*X**2+c*Y**2==(m+c)*T**2+2*cost
            assert P**2/(2*m)+P**2/(2*c)==cost
        print(m,c,*map(sh,[cost,T+abs(P)/c,T-abs(P)/c,*[abs(P)/c/U for U in (10,100,1000)]]))
# Geometric sign bound with fixed central and exterior probes.
a=R('.16'); H=v(h); B=v(b); w=R('.002'); N=8
log=lambda x:v(x).log()
C=lambda x:-(1-x).log()
alias=lambda x:C(v(x)**N)/N
lam=R.pi()/(3*log(2))
cap=R('2.002')
def angular(r):
    z=B+w
    return alias(r/4)+H*log((4+r)/r)+(1+H)*(C(z/r)+C(z/(4-r)))+H*log(4/r)
park=alias(R(1)/4)+H*C(R(1)/4)+(1+H)*(C((w+B)/16)+C((w+B)/12))
osc=log((4+2*w+R('.05'))/R('.05'))+R('.5')
far=2*a/(16-B-10)**2
lip=(4+2*w)/((10-w)*(6-w))
shift=lip*(2*a*(1+H)).sqrt()
residual=park+shift+far*(osc+C((4+2*w)/(16-B-w)))+(cap-2*(1-H)+far)*osc
def error(r,extra):return lam*((1+H)*(angular(R(r))+extra))
ideal=(R.pi()/12).sin()
honest=R('.5')-(error(1,park)+error(2,park))/2
rival=ideal+(error(1,residual)+error(2,residual))/4
two=2*(2*log(80)/10000).sqrt()/R('.8')
print('far lost, Lipschitz, shift, residual',*map(sh,[far,lip,shift,residual]))
print('honest floor, rival ceiling, 2e, signed gap, TV floor (balanced labels)',*map(sh,[honest,rival,two,honest-rival,(honest-rival)/2]))
assert honest>rival+two and (honest-rival)/2>v(eps)
# Finite spectral gate, incoming angular impulse and forward time.
E=(250*R.pi()/(3*log(2))).sqrt(); P=E/1000
print('pi/(2 h p_j a), T/a, U=10 transverse corner lag for active, co route 15')
print(*map(sh,[R.pi()*8/(2*H*P*10**12),800/(P*10**12),R(1)/80,R(225)/20]))
