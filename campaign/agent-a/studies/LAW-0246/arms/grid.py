"""Linear response calculation and finite controls. The units have c=L=1."""
from math import pi, cos, sin, sqrt, comb
from cmath import exp
from itertools import product
from scipy.integrate import quad
import numpy as np
import z3 as z

M, phase, x = sqrt(2), .37, .7+6*pi
def direct(w,u,v,p=phase):
    # Split the diamond at its waist. Integral normalized to (v-u)^4 for density 1.
    a,b=sorted([u,v])
    mid=(a+b)/2
    f=lambda t: cos(w*t+p)
    return 32*(quad(lambda t: (t-a)**3*f(t),a,mid,epsabs=1e-11)[0]
              +quad(lambda t: (b-t)**3*f(t),mid,b,epsabs=1e-11)[0])

def response(w,u,v,p=phase):
    return (192/w**4*exp(1j*p)*(
        ((w*(v-u)/2)**2-2)*exp(1j*w*(v+u)/2)+exp(1j*w*u)+exp(1j*w*v))).real

def clock(w,u,v,p=phase):
    return (sin(w*v+p)-sin(w*u+p))/w

def report(name,pr,read,limit=None):
    errors=[abs(read(x,u,v)-sum(a*read(w,u,v) for a,w in pr)) for u,v in gates]
    if limit is not None:
        assert max(errors)<limit
    else:
        assert max(errors)>1e-3
    print(name, 'below 1e-8' if limit else 'max raw mismatch %.6g'%max(errors))

grid=[(2*n,2*M*m) for n,m in product(range(7),repeat=2)]
for w in (x,.7,2*pi,4*pi):
    assert all(abs(direct(w,u,v)-response(w,u,v)) < 1e-8*max(1,abs(direct(w,u,v))) for u,v in grid)
    print('quadrature omega=%.8g, all 49 gates pass'%w)
# Opposite phases at 2pi have identical cosine terms in a^4.
for u,v in product([2*i for i in range(7)],repeat=2):
    assert abs(response(2*pi,u,v,pi/2))<1e-8 and abs(clock(2*pi,u,v,pi/2))<1e-8
assert abs(response(2*pi,2,2*M,pi/2))>.01
print('blind sine at 2pi on arm one, raw cross %.7g'%response(2*pi,2,2*M,pi/2))

r=[.7+2*pi*i for i in range(3)]
A=np.linalg.solve(np.array([[(x/y)**j for y in r] for j in (1,2,4)]),np.ones(3))
triple=list(zip(A,r))
# First-order tensor finite-difference ghost with positive distinct frequencies.
ghost=[]
for j,k in product(range(5),repeat=2):
    if j+k==0:
        continue
    w=x+2*pi*(j+k/M)
    ghost.append(((-1)**(j+k+1)*comb(4,j)*comb(4,k)*(w/x)**4,w))
for scale in (1,M):
    gates=[(2*n*scale,2*m*scale) for n,m in product(range(7),repeat=2)]
    for fn in (clock,response):
        report('triple '+str(scale)+' '+fn.__name__,triple,fn,1e-8 if scale==1 else None)
        report('ghost '+str(scale)+' '+fn.__name__,ghost,fn,1e-8)
gates=grid
for pr,name in [(triple,'triple'),(ghost,'ghost')]:
    report(name+' cross',pr,response)

# Strongest parent rival, first two arms. Means in mu units.
u,v=2,2*M
diff=abs(response(x,u,v)-sum(a*response(w,u,v) for a,w in triple))
print('triple fractional cross deviation per eps %.8g'%(4*diff/(v-u)**4))
full=.802*x**4*abs((v-u)/2)**4
eps=7.65e-29
print('cross mean %.8g SNR %.8g'%(full,sqrt(full)*4*eps*diff/(v-u)**4))
print('5-sigma expected counts %.8g'%((5*(v-u)**4/(4*eps*diff))**2))

def check(name,s,result):
    s.set(timeout=15000)
    out=s.check()
    print(name, out)
    assert out==result
    if out==z.sat:
        print('witness',sorted((str(d),str(s.model()[d])) for d in s.model().decls()))

print('Z3',z.get_version_string())
# A pair of ratio aliases requires a common multiplier. Express the squared relation for bounded integers.
a,b=z.Ints('a b')
for h in (2,4):
    s=z.Solver()
    s.add(a>=1,a<=32,b>=1,b<=64,b*b==h*a*a)
    if h==4:
        s.add(a==1)
    check('squared ratio '+str(h),s,z.unsat if h==2 else z.sat)

# Reduced triangular-filter test on two branches, exact linear arithmetic over rationals.
for i,(U,V) in enumerate([(1,2),(2,1),(2,3),(1,1)]):
    s=z.Solver()
    A,B,C=z.Reals('A B C')
    s.add(A==1)
    P=[A,B,C]
    for t,w in ((-1,U),(-1,U),(2,V),(2,V)):
        a0,b0,c0=P
        P=[(w-1)*a0,(w-1)*b0+2*t*w*a0,(w-1)*c0+w*t*b0+w*t*t*a0]
    s.add(*[p==0 for p in P])
    if i==3:
        s.add(B==0,C==-2)
    check('mixed residual nodes '+str((U,V)),s,z.sat if i==3 else z.unsat)

# Polynomial identity of each marginal cancellation for any real offset and spacing.
s=z.Solver()
d,h=z.Reals('d h')
fails=[]
for p in range(4):
    terms=[(-1)**j*comb(4,j)*((d+h*j)**p if p else z.RealVal(1)) for j in range(5)]
    fails.append(z.simplify(z.Sum(terms),som=True)!=0)
s.add(z.Or(*fails))
check('fourth differences through cubic',s,z.unsat)

# Exploratory interval check for the one cited fractional contrast.
from flint import arb,arb_mat,ctx
ctx.prec=160
wb=[arb('.7')+2*arb.pi()*i for i in range(4)]
xb=wb.pop()
coeff=arb_mat([[(xb/y)**j for y in wb] for j in (1,2,4)]).solve(arb_mat([[1],[1],[1]]))
def kernel(w):
    center=1+arb(2).sqrt()
    h=(arb(2).sqrt()-1)*w
    return 48*(h*h-2+2*h.cos())/h**4 * (arb('.37')+w*center).cos()

contrast=abs(kernel(xb)-sum(kernel(w)*coeff[i,0] for i,w in enumerate(wb)))
def enclose(name,val,lo,hi):
    assert arb(lo)<val<arb(hi)
    print('Arb',name,lo,hi)
enclose('first cross contrast',contrast,'1.4554746','1.4554748')
enclose('conditional 5-sigma count budget',(5/(contrast*arb('7.65e-29')))**2,'2.01654e57','2.01655e57')
