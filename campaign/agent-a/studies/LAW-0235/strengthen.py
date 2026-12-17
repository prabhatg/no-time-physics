import sympy as S
import z3 as z
import mpmath as mp
u,v,c,a,h,T=S.symbols('u v c a h T',positive=True)
d=1-1/u
B=-u**2+4*u+4+2/u
E=(v-1)/u*((2/u-1)*(v*v+v+1)+3*(v+1))
X=c*(u**3+v**3-2)
Y=c*(2-u**2-v**2)
assert S.cancel(9*d+(2-u)*X/u**2-3*Y/u-9*d-c*(d*B+E))==0
D=(X+6*c-3*c*(u*u/a+v*v/h))/2
Kr=h*v**3*(3+2*D/v)+3*c*v**4
A=a*u
q=v/u
assert S.cancel(Kr/(h*v*v*c*u**3)-(1+q**3+4/u**3+3*q/(c*u*u)-3/A))==0
G3=-2*X-u**2*(T-12+3*a)+3*c*u**4*(4/u-a)
assert S.cancel(G3/u**2+(T-12)+3*a-c*u*(10-2*q**3-3*A+4/u**3))==0
print('force factor, kinetic and gradient diagonal identities verified')
def test(name,*conds,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*conds)
    status=s.check()
    print(name,status)
    assert status==expect
u,v,t,A,b,d,q,s,y,c=z.Reals('u v t A b d q s y c')
test('visible coefficient',u>=1,(-u*u+4*u+4)*u+2>10*u)
test('other coefficient',u>=1,v>0,v<=1,(2-u)*(v*v+v+1)+3*u*(v+1)<=0)
test('slow calibration can hide one boost',b>1.33,b*s==1,s>0,expect=z.sat)
test('light also agrees',b>1.33,b*s==1,s==1)
test('large u',t>=12,15*d>2*t,u>0,c>0,c<.01,d==c*u,z.Or(d<=1.6,u<=160))
test('ratio bound',u>160,q>=2,A>0,(10-2*q**3-3*A)*u**3+4>0)
test('kinetic correction',u>160,q>0,q<2,d>1.6,4*d+3*q*u**2>=.024*d*u**3)
test('joint penalty',y>0,A>0,(1.024+y)*A>3,2*y+3*A<=6.4)
test('strong threshold',d>1.6,u>160,t>=12,2*y+3*A>6.4,
     t*u**3<d*((10-2*y-3*A)*u**3+4),d<=3.2)
test('rank null prerequisite',c>0,c<.01,d>3.2,v>0,2*(d**3+v**3-2*c**3)<=12*v**2)
mp.mp.dps=60
p=mp.mpf('.0086543123993')
r=1-2*p
def Q(t):return 3*(t*mp.cosh(t)-mp.sinh(t))/t**3
def Y(t):return (1+t)*mp.exp(-t)
print('linear finite sphere L F(1)/F(3)-1 F(6)/F(3)-1')
for L in ['.1','1.8','2.4']:
    m=mp.sqrt(mp.mpf('4.24e-6')/mp.mpf(L))
    n=m/mp.sqrt(r)
    def force(x):return p+2*(Q(m)*Y(x*m)+r*Q(n)*Y(x*n))/3
    print(L,*(mp.nstr(force(x)/force(3)-1,11) for x in [1,6]))
