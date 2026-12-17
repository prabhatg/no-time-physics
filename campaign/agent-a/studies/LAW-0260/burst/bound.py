import z3 as z
from flint import arb as A,ctx
def test(name,want,*args):
 s=z.Solver();s.add(*args);assert s.check()==want
 print(name,want)
a,b,c,d,e,g,k,x=z.Reals('a b c d e g k x')
test('variation',z.unsat,a>=0,b>=a,c>=d,d>=0,c<=1,b*d-a*c>b-a)
test('twin',z.unsat,a==b,a>0,100*a>91*(a+b))
test('slow',z.sat,a>=0,b>0,c>0,d>0,a*c==b*d,b<a)
test('blocked',z.unsat,a>=0,a<=1,a*(1-a)>1/4)
test('return',z.unsat,a*a+b*b==1,4*a*a*b*b>1)
test('trapped',z.unsat,x==0,(1-x**4)**2<=e,e<1)
test('loss',z.sat,e==1,x>0,(1-x**4)**2<e)
test('stable',z.sat,g==0,k==0,g==k*k)
test('decay',z.unsat,g==k*k,k>0,g<=0)
for ctx.prec in (160,256):
 G=A('1552498.707');M=A('2.435e18');f=(M*A('.938272')).sqrt()
 rt=A(2).sqrt();L=A('9.906731731e-13');pi=A.pi()
 P=A('1e5');y=A('.001')
 B=2*G**2*(L*rt+6*y)
 mass=f*rt.sqrt()*(L+y*rt)
 low=2*(P+mass)*P**3/(pi*pi)
 high=6/(pi*pi)*((1+pi/8)*B/2)**2*((f/P).log()+mass/P)
 total=(low+high)/G**4
 def show(label,*vals):print(ctx.prec,label,*(v.str(9) for v in vals))
 show('mass_B_low_high_total',mass,B,low/G**4,high/G**4,total)
 assert total<A('.01')
 kap=A('1e-8');vev=A(246);mb=A('4.2');hbar=A('6.582119569e-25')
 delta=kap*vev/rt
 ratio=mb/(mb**2+delta**2).sqrt()
 show('delta_light_slope_loss',delta,1-ratio)
 for mass in (f*(L+y),A(6000),A(3000)):
    tau=16*pi*hbar/(mass*kap**2)
    # 0.1 s of effective unblocked decay, boosts <= 10^5 and width >= one tenth
    depth=A('.1')/(A('1e6')*tau)
    cap=G/A('.4374643e-9')*(-depth).exp()
    show('mass_mixing_lifetime_depth_fraction',mass,delta/mass,tau,depth,cap)
    assert depth>800 and cap<A('1e-300')
