from flint import arb as R, ctx
import sympy as S
import z3 as Z
ctx.prec=180

def out(label,*v):
    print(label,*[x.str(13) for x in v])

i=S.I
I=S.eye(2)
X=S.Matrix([[0,1],[1,0]])
Y=S.Matrix([[0,-i],[i,0]])
T=S.diag(1,-1)
def d(u,v):return -i*(u*v-v*u)
a,u,v,p,q=S.symbols('a u v p q',real=True)
A,B=a*X,a*Y
F=d(A,B)
assert F==2*a**2*T
j1,j2=d(B,-F),d(A,F)
assert j1==-4*a**3*X and j2==-4*a**3*Y
assert d(A,j1)+d(B,j2)==S.zeros(2)
assert (F*F).trace()==8*a**4
assert (j1*j1+j2*j2).trace()==64*a**6
K=(p*I-A)**2+(q*I-B)**2
assert S.expand(K.det())==(p**2+q**2)**2+4*a**4 or S.expand(K.det()-(p**2+q**2)**2-4*a**4)==0
assert S.expand(K.trace())==2*(p**2+q**2+2*a**2)
U=I*S.cos(u)+i*X*S.sin(u)
V=I*S.cos(v)+i*Y*S.sin(v)
assert S.trigsimp((U*V*U.H*V.H).trace()-2+4*S.sin(u)**2*S.sin(v)**2)==0
print('curvature, holding currents, energy, spectrum and rectangle exact')

# D U in transverse polar coordinates at angle zero.
r=S.symbols('r',positive=True)
P=U.subs(u,a*r)
angular=i*Y*S.sin(a*r)
lap=P.diff(r,2)+P.diff(r)/r-i*X*S.sin(a*r)/r**2
H=-lap+2*i*(A*P.diff(r)+B*angular/r)+2*a**2*P
scalar=a**2*S.cos(a*r)-a*S.sin(a*r)/r
radial=a**2*S.sin(a*r)-a*S.cos(a*r)/r+S.sin(a*r)/r**2
assert S.simplify(H-scalar*I-i*radial*X)==S.zeros(2)
assert S.simplify((P.H*H).trace()/2-a**2+2*a*S.cos(a*r)*S.sin(a*r)/r-S.sin(a*r)**2/r**2)==0
print('cone angular and trace reductions exact')

pi=R.pi()
for tag,x,y in [('square',pi/2,pi/2),('stretched',pi,pi/4)]:
    m=(1+2*(1-2*x.sin()**2*y.sin()**2))/3
    n=(1+2*(2*x*y).cos())/3
    out(tag+' noncommuting and commuting',m,n)
    assert abs(n-m)>R('.5')
x=pi+R(0,'.01')
sinc=x.sin()/x
N=2*(1-sinc*sinc)/3
D=2*x**2/9
out('normalized cone values',N,D)
h=R('1e-8')
def tail(k):return k*k*h/8/(1-k*h/24)
def aperture(ch,k,lip):
    er=R('.01')+lip*h.sqrt()+tail(k)+tail(1)
    return ch+R(0,er.upper())
n=aperture(N,9,18)
w=aperture(D,17,76)
out('finite interior N bounds',n.lower(),n.upper())
out('finite interior Cartan bounds',w.lower(),w.upper())
assert n>R('.654') and n<R('.679')
assert w>R('2.16') and w<R('2.23')
# At x_heat=1
nc=(-R(2)).exp()*(1+pi.sqrt()*R(1).exp()*R(1).erf())
ab=2/R(2).sinh()
out('heat N, Cartan, difference, floor',nc,ab,nc-ab,8*(-R(2)).exp()/15)
assert nc-ab>R('.1')
# Parent moment brackets (LAW-0220 magnet.log)
m2,m3=R('.06504655'),R('.04555698')
out('unit negative energy and trace absolute floors',m2/(45*pi*pi),2*m3/(135*pi*pi))
assert m2/(45*pi*pi)>R('.000146')
assert 2*m3/(135*pi*pi)>R('.000068')
def reject(tag,*eq):
    s=Z.Solver()
    s.add(*eq)
    ans=s.check()
    print(tag,ans)
    assert ans==Z.unsat
p,a,n,w=Z.Reals('p a n w')
reject('positive lower branch',p>=0,a>0,p*p+2*a*a-2*a*p < a*a)
reject('seagull removal at p=a',a>0,p==a,p*p-2*a*p>=0)
reject('same reading after tolerances',n<=Z.Q(679,1000),w>=Z.Q(216,100),n==w)
reject('nonzero curvature and zero source',a*a>0,64*a**6==0)
