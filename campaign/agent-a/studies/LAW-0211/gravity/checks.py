import z3 as z
import sympy as s
b,c,f,p,t,r,X,Y,g,j,k,d,h=z.Reals('b c f p t r X Y g j k d h')
def test(name,*h):
    q=z.SolverFor('QF_NRA')
    q.add(*h)
    assert q.check()==z.unsat
    print(name,'unsat')
test('rational lower',p>0,(t-r)*p==b**2,r>t)
test('complement upper',k>=0,t<=g,d<=k*t-r,r>k*g-d)
# b=beta^2. Clear common beta and positive numerical denominators.
test('scalar all rows',b>=0,b<=1,22*c>=0,84*c*b*8>9*10*22*c)
test('old Dirac',b>=0,b<=1,8*(5-2*b)*b>9*10*(6-2*b))
test('visible',b>=0,b<=1,9*r>=1,8*b>9*4*r*(3-b))
test('group',b>=0,b<=1,8*b>9*12)
test('inverse mapping',p>0,c>0,g>0,j>0,g==j/(p+c),g*(p+c)!=j)
test('two-sided 1pct conflict',r>0,p>0,99*r>101*p,100*b<=101*p,100*b>=99*r)
# Independent symbolic partial-fraction reconstruction for arbitrary monic numerator
x=s.Symbol('x')
for exps in [[0],[-2,0,2],list(range(-2,3)),list(range(-3,4)),list(range(-4,5)),list(range(-6,7,2))]:
    Q=[s.Rational(2)**i for i in exps]
    m=(len(Q)+1)//2
    c=s.symbols('c0:'+str(m))
    P=s.prod(x+q for q in Q)
    f=x**m+sum(v*x**i for i,v in enumerate(c))
    d=sum(Q)-2*c[-1]
    R=s.Poly((x-d)*P-f**2,x)
    for q in Q:
        V=s.cancel(P/(x+q))
        R+=s.Poly(V*f.subs(x,-q)**2/V.subs(x,-q),x)
    assert R.is_zero
    print('arbitrary monic numerator identity',exps)
f,c=z.Reals("f c")
test('dual positive', f>=0,f<=1,f*b>0,f*b>b)
test('paired deficit',f>=0,f<=1,p>=0,g>=0,p<=g*b,f*p+g*(1-f)*b<p)
test('old Dirac monotonic derivative',b>=0,b<=1,b*(1-b)>=(3-b)*(5-2*b))
test('finite Jensen',p>0,t>=0,r>=0,
     t*(p+r)**2 > r*(t+p)*(p+r)+p*(t-r)*(t+p))
test('causal incompatibility',c>=0,t<=.118,c>=.13195,99*c<=101*t)
