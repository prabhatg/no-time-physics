import z3 as z
from flint import arb as A,ctx
ctx.prec=180
pi=A.pi()
M=A('2.435e18')
mp=A('.938272')
g=A('106.75')
h=pi*(g/90).sqrt()
alpha=A('.06')
gs=4*pi*alpha
k=gs**3*(A('2.25')/gs).log()/(64*pi**5)
T=A(1552499)/(pi*pi*g/30).root(4)
L=k*T/(mp*h)
u=A('.01')
b=1-u
ymax=u*g
x=A('.1')+min(L*ymax,(L+ymax)/b)/(4*g)
d=A(43)/7*(A('10.75')/g).root(3)
# Off-shell energy injection integrated in the massless, classical EFT.
ga=alpha/(2*pi*(M*mp).sqrt())
seed=48/pi**5*ga**4*M*T**3/(3*h*pi**2*g/30)
for key,v in [('ceiling',T),('opacity',L),('gluon_x_bound',x),('gluon_w_bound',x**4),('seed',seed),('seed_root',seed.root(4)),('triplet_g_factor',(g+A('10.5'))/g)]:
    print(key,v.str(11))
for t in map(A,['.3','.1374']):
    print('maxW',t,(t/(A('7.4472')+t)).str(10),'atU.01',((t-(d+t)*u)/(A('7.4472')+t)).str(10))
assert x**4<A('.00016')
v,w,a,r,l,x,y=z.Reals('v w a r l x y')
base=[v+w+a==1,v>0,w>=0,a>=0]
def check(name,out,*eq):
    s=z.SolverFor('QF_NRA')
    s.add(*base,*eq)
    result=s.check()
    print(name,result)
    assert result==out
test=2.857*a+7.447*w<.3*v
check('budget',z.unsat,w>=.039,test)
check('cold',z.sat,w==.0001,a==.01,test)
check('warm',z.unsat,w>=.04,test)
check('equal',z.unsat,w==v,test)
check('root',z.unsat,x>=0,x<=.112,a<=.01,w==x**4,2.859*a+7.448*w>=.1374*v)
check('noSeed',z.sat,w==0,r==0,a>0,r==l*w,l>1)
check('damping',z.unsat,x>=0,x<=1,y>=0,y<=1,x**4+y**4==1-a,x**3+y**3<1-a)
