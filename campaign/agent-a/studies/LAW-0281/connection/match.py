from itertools import permutations
from fractions import Fraction as Q
from flint import arb as R, ctx
from z3 import Solver, Real, Int, RealVal, sat, unsat
ctx.prec=160
def line(label,*a):
    print(label,*(x.str(10) if isinstance(x,R) else x for x in a))

# Sectional curvatures R^{ab}=K_ab e^a wedge e^b. Polynomial in k=L^-2.
# The 4-form coefficient of each volume term is signed by *two* permutations.
K={(a,b):Q(2*a+3*b+1,7) for a in range(4) for b in range(a+1,4)}
def check(C):
    Rscalar=2*sum(C.values())
    def curv(i,j):return C[tuple(sorted((i,j)))]
    lin=const=quad=0
    for a,b,c,d in permutations(range(4)):
        x,y=curv(a,b),curv(c,d)
        const+=x*y
        lin-=x+y
        quad+=1
    assert lin==-4*Rscalar and quad==24
    line('wedge polynom',const,lin,quad,'scalar',Rscalar)
check(K)
check({pair:Q(1,3) for pair in K})

# Planck 2018 TT TE EE lowE + lensing flat baseline, illustrative box.
pi=R.pi()
c=R(299792458)
Mpc=R(648000)*149597870700*10**6/pi
hbarOverk=R('6.62607015e-34')/(2*pi*R('1.380649e-23'))
for h,o,lp in [('67.36','.6847','1.616255e-35'),('66.82','.6774','1.616237e-35'),
               ('67.90','.6920','1.616273e-35')]:
    H=1000*R(h)*R(o).sqrt()/Mpc
    L=c/H
    C=3/(L*L)
    z=C*R(lp)**2
    g2=16*pi*z/3
    line('inputs',h,o,lp)
    line('Hinf L Lambda_c ellP^2_Lambda_c g^2 g',H,L,C,z,g2,g2.sqrt())
    line('beta_s T_K v_length_m',2*pi/H,H*hbarOverk/(2*pi),L/100)
    assert 4*R('1e-121')<g2<6*R('1e-121') and g2<R('1e-118')
    assert R('2.7e-122')<z<R('3e-122')

def ratio(gap):return (-2*pi*gap).exp()
for E in [1,10]:
    y=ratio(E)
    line('E/H ratio trials_for_95pc_click',E,y, R('.05').log()/((1-y/(1+y)).log()))
line('fixed E doubled L',ratio(2),'difference',ratio(1)-ratio(2))
assert ratio(1)-ratio(2)>R('.0001')
def query(label,expect,*rules):
    s=Solver()
    s.add(*rules)
    result=s.check()
    assert result==expect
    print(label,result)

g,y=Real('g2'),Real('y2')
box=[g*10**121>=4,g*10**121<=6,100*y>=1,y<=2]
query('common',unsat,*box,g==y)
query('independent',sat,*box,g*10**121==5,2*y==1)
n=Int('n')
query('mixed count',unsat,n+45+10==105,n!=50)
a=Real('a')
query('one trace opposite kinetic signs',unsat,a>0,-a>0)
b,e=Real('beta'),Real('E')
query('fixed gap',unsat,b>0,e>0,2*b*e==b*e)
query('scaled gap',sat,b==1,e==2,2*b*(e/2)==b*e)
