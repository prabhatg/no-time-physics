import sympy as S
import z3
from scipy.integrate import quad
from math import pi,sqrt
from scipy.stats import norm
# Conditional U-statistics. Each unordered k-tuple has k! labels.
def ab(k):return -S.Rational(k,3*(4*k+2)*(4*k+6)),S.Rational(k,3*(4*k+6))
J=S.Matrix([[c-k*d for c,d in zip(ab(k),ab(1))] for k in [2,3]])
print('q2 q3 matrix and inverse',J,J.inv())
# mean in a unit diamond. u=t+.5+r, v=t+.5-r
u,v=S.symbols('u v')
def avg(f):
    return S.cancel(sum(c*12/S.Integer(j+1)/(i+j+2) for (i,j),c in S.Poly((u-v)**2*f,u,v).terms()))
a,b=(u*v)**2,((1-u)*(1-v))**2
q2=a+b
p2=avg(q2)
q3=p2*(a*a+b*b)+2*a*b
p3=avg(q3)
print('flat tuple probabilities',p2,p3)
assert avg(1)==1 and p2==S.Rational(1,10)
cov=S.zeros(2)
h=[2*(q2/p2-1),3*(q3/p3-1)]
for i in range(2):
    for j in range(2):cov[i,j]=avg(h[i]*h[j])
rvar=(J.inv()*cov*J.inv().T)[0,0]
print('joint scaled covariance',cov,'R variance coefficient',rvar, 'sd',float(S.sqrt(rvar)))
for delta in [1e-2,1e-6,1e-9]:
    print('delta, asymptotic marks, sd at 1e12',delta,'%.6g'%((3+norm.ppf(.9))**2*float(rvar)/delta**2),'%.6g'%sqrt(rvar/10**12))
# verify chain coefficients for conformal density on Minkowski via symbolic moments
# x²=r²−t² and Omega=1/(1+kappa*x²)
m=-(u-S.Rational(1,2))*(v-S.Rational(1,2))
d=S.Matrix([avg(-4*m*y) for y in h])
print('density test',d,'recovered trace and Ricci00',J.inv()*d)
assert J.inv()*d == S.Matrix([48,-12])
A,B,C,D,E,G,H,I,K,L=S.symbols('A B C D E G H I K L')
R=S.Matrix([[A,B,C,D],[B,E,G,H],[C,G,I,K],[D,H,K,L]])
trace=-A+E+I+L
def ric(t,i=0,x=0):
    e=S.eye(4)
    w=t*e[:,0]+x*e[:,i]
    return (w.T*R*w)[0]
def coeff(r,k=1):return ab(k)[0]*trace+ab(k)[1]*r
def reading(t,i,x):
    r=ric(t,i,x)
    return J.inv()*S.Matrix([coeff(r,k)-k*coeff(r) for k in [2,3]])
def pairs(t):
    return sum((reading(t,i,s)[1] for i in [1,2,3] for s in [1,-1]))/2
null=sum(ric(1,i,s) for i in [1,2,3] for s in [1,-1])/2
assert S.expand(pairs(S.sqrt(2))-7*reading(1,0,0)[1]-trace)==0
assert S.expand(null-4*A-trace)==0
assert S.expand(reading(1,0,0)[0]-trace)==0
print('general tensor trace, paired boosts and null checks passed')
def check(label,result,*eq):
    so=z3.Solver()
    so.add(*eq)
    assert so.check()==result
    print(label,result)
    if result==z3.sat:
        M=so.model()
        print(' '.join(str(x)+'='+str(M[x]) for x in sorted(M,key=str)))
        assert all(z3.is_true(M.eval(e)) for e in eq)
r,f,g,k=z3.Reals('r f g k')
def row(i,a,b):return sum(z3.RealVal(str(J[i,j]))*x for j,x in enumerate([a,b]))
check('two counts unique',z3.unsat,row(0,r,f)==0,row(1,r,f)==0,z3.Or(r!=0,f!=0))
check('one count ambiguous',z3.sat,r==1,row(0,r,f)==0)
check('density changes apparent trace, same null average',z3.sat,k>0,r==48*k,f==-12*k,r+4*f==0,r==1)
check('timelike test',z3.unsat,k>0,r==48*k,f==-12*k,r+4*f==0,f==0)
check('clock ambiguity',z3.sat,g>0,g*2**4==1)
def overlap(x):
    q=((sqrt(x*x+4)-x)/2)**2
    return q*q*(3-q)/(1+q)
for d0 in [.5,1,1.5]:
    T=sqrt(1+d0*d0/4)
    def integrand(x):
        h=(1-d0*x)/(2*T)
        return quad(lambda t:t*t-x*x,x,h)[0]+quad(lambda t:(T-t)**2-(x+d0/2)**2,h,T-x-d0/2)[0]
    H=2*pi*quad(integrand,0,(T-d0/2)/2)[0]/(pi/24)
    print('arm ratio, exact overlap formula, slice integral',d0,'%.12g'%overlap(d0),'%.12g'%H)
    assert abs(H-overlap(d0))<1e-8
print('clock ratios',16**.25, (16*2)**.25)
print('overweight intersection to make d=1 look like .5',overlap(.5)/overlap(1),'outside', (1-overlap(.5))/(1-overlap(1)))
