from flint import arb,ctx
from z3 import Solver,Real,Int,Reals,Ints,Q,sat,unsat
from math import comb
ctx.prec=170
def show(label,*x):print(label,*(z.str(11) for z in x))
def query(name,goal,*args):
    s=Solver()
    s.set(timeout=5000)
    s.add(*args)
    status=s.check()
    print(name,status)
    assert status==goal
x,y,n,m=Reals('x y n m')
i,j=Ints('i j')
query('single band',sat,x==Q(5,2),y==Q(3,2),x-y==i)
query('two bands exact',unsat,x>=0,y>=0,x<=14,y<=14,x!=y,x-y==i,16*(x-y)==15*j)
query('two bands outside window',sat,x==Q(5,2),y==Q(35,2),x-y==i,16*(x-y)==15*j)
query('clock alias',sat,x==Q(215,100),n==0,y==2,m==Q(15,100),x+n==y+m)
query('internal delay',sat,x==Q(35,100),n==0,y==0,m==x,x+n==y+m)
query('bounded unwrap',unsat,x>=0,x<=14,y>=-0.011,y<=0.011,m>=-0.011,m<=0.011,
      (15*(m-y)-y)**2>=Q(1,4))
query('separable bound',unsat,x*x+y*y<=1,m*m+n*n<=1,-x*m+y*n>1)
query('postselection attack',sat,x==1,y==1,m==0,n==0,x*x+n*n<=1,y*y+m*m<=1,x*x+y*y>1)
def coeff(n,e,d,c2):
    B=e*e*n*(n+1)/2
    A=(1+e*n)**2-B
    return 4*B*(1-d)**2/(A*A-B*B*c2)
N=2500000
err=arb('.003')
failure=26*(-N*err**2/2).exp()
show('union13, independent preparations',failure,arb(9*N))
assert failure<arb('.01')
nom=arb('.223')
for ratio in [arb(1),arb(16)/15]:
    for u in [arb('2.5'),arb('1.8')]:
        s,c=(ratio*u*2).sin_cos_pi()
        a,b=[coeff(arb('.25'),arb('.8'),arb('.0005'),z*z)*z for z in (c,s)]
        show('r, phase, Xcos, Xsin',ratio,u*ratio,a,b)
n=arb('.250','.002')
e=arb('.800','.002')
d=arb('.0005','.0005')
scale=coeff(n,e,d,arb('.5','.5'))
offset=abs(scale/nom-1)+err/nom+arb('.002')
phase=(arb(2).sqrt()*offset).asin()/(2*arb.pi())
show('contrast, component error, cycle error',scale,offset,phase)
assert phase<arb('.011')
freq=arb('193.5e12')
show('duration fs, length um, errors fs um',arb('2.15')/(2*freq)*10**15,arb('.35')*299792458/(2*freq)*10**6,
     arb('.011')/(2*freq)*10**15,arb('.011')*299792458/(2*freq)*10**6)
show('mean incident photons, J two bands one parity setting',arb(9*N),arb('6.62607015e-34')*freq*N*(5+arb(64)/15))
# Parity extension. Condition on j source pairs in B. Transition p[k] is probability
# k ports occupied without dark counts. Extra dark Bernoulli clicks at empty ports.
D=32
dark=arb('.000005','.000005')
P=[arb(1)]
zz=arb(0)
tails=[arb(0),arb(0)]
w=n/(n+1)
for j in range(14):
    prob=w**j/(1+n)
    parity=sum(t*(-1)**k*(1-2*dark)**(D-k) for k,t in enumerate(P))
    zz+=prob*parity**2
    for a in (2,3):
        tails[a-2]+=prob*sum(P[a:])
    P=[(P[k]*(1-e*(D-k)/D) if k<len(P) else 0)+(P[k-1]*e*(D-k+1)/D if k else 0) for k in range(len(P)+1)]
zz+=arb(0,w**14)
p2,p3=[t+arb(0,w**14)+arb('.00016','.00016') for t in tails]
peak=coeff(n,e,dark,arb('.999998','.000003'))*arb('.999999','.000002')
# Upper worst-case guard from two measured tails, include simultaneous inference twice.
alpha=arb(D-1)/D
beta=alpha*(D-2)/D
penalty=4*((p2+2*err)/alpha/D+(p3+2*err)/beta+D*arb('.00001'))
gap=peak+zz-4*err-penalty-1
show('parity lower proxy, tails 2 and 3, peak, penalty, margin',zz,p2,p3,peak,penalty,gap)
show('separability test guaranteed margin',gap.lower())
assert gap>arb('.01')
assert phase<arb('.011')
show('calibration for roundtrip nm at higher band', arb('.002')*299792458/(4*arb.pi()*freq*16/15)*10**9)
# Independent finite Fock verification at phase zero, unity visibility, e=.8 and d=0.
# H is the threshold difference pulled through each balanced splitter in
# fixed local total N, with no-click factor (1-e)^r on r photons.
# Maximally entangled bin index in each total-N sector implies E=tr(H^2)/(N+1).
from fractions import Fraction as F
loss=F(1,5)
w=F(1,5)
partial=sum((1-w)**2*w**j*sum((loss**k-loss**(j-k))**2 for k in range(j+1)) for j in range(22))
tail=w**22*(23-22*w)
c=coeff(arb('.25'),arb('.8'),arb(0),arb(1))
rem=c-arb(partial.numerator)/partial.denominator
assert rem>0 and rem<arb(tail.numerator)/tail.denominator
show('Fock positive peak, remainder',c,rem)
