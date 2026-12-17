from flint import arb as A,ctx
import z3 as z
ctx.prec=170
def test(name,result,*args):
    s=z.Solver();s.add(*args)
    assert s.check()==result
    print(name,result)
# u,d,u',d' count net singlet quarks (signed), six times hypercharges 4,-2
u,d,w,b,n=z.Ints('u d w b n')
rule=[4*u-2*d==0,4*w-2*b==0,u+d+w+b==0,u+d>0,n==sum(z.If(i>=0,i,-i) for i in [u,d,w,b])]
test('underSix',z.unsat,*rule,n<6)
test('six',z.sat,*rule,n==6)
test('sixUnique',z.unsat,*rule,n==6,z.Or(u!=1,d!=2,w!=-1,b!=-2))
x,y,a,r,t=z.Reals('x y a r t')
test('sphaleronsBoth',z.unsat,79*x==28*a,79*y==-28*a,x+y!=0)
test('sphaleronsVisible',z.unsat,79*x==28*a,y==-a,a>0,-100*y<=105*x)
test('onePhase',z.unsat,t==0,x==r*t,x!=0)
test('twoParents',z.sat,0<r,r<1,t==1,x==r*t,10000*x>1)
test('equalRates',z.sat,x==.5,y==.5,a==0,x+y==1)
test('positiveYield',z.unsat,r<=1,r>=0,a>0,t>0,t<=1,x==a*t*r,x>a)
# symmetric survivors with NR Maxwell input, entropy g_s>=10.75, g_rho<=120
m=A('5.0666688');xi=A('.24');T=m/(30*xi);Y=A('8.6e-11');M=A('2.435e18')
s=2*A.pi()**2*A('10.75')/45*T**3
H=A.pi()*(A(120)/90).sqrt()*T**2/M
eq=2*(m*m/(60*A.pi()))**A('1.5')*A(-30).exp()/s
# 20% headroom for nonrelativistic Bessel correction
floor=(A('1.2')*eq/Y)**2
for sig in ['1e-9','1e-6','.1']:
    tau=Y*A(sig)*s/(2*H)
    residual=(-tau).exp()+floor
    print('tau, minorityFractionBound',sig,tau.str(11),residual.str(11))
    if sig=='1e-6': assert residual<A('1e-7')
print('unequal conversion', (A('5.4')*79/28).str(12))
print('Gapped antimatter solution test needs a radiation bath')
