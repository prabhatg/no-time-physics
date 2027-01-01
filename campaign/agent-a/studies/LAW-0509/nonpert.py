"""Conservative rational checks for the exact central-potential test."""
from fractions import Fraction as Q
from math import factorial
def term(x,n):
    return (-x)**n/factorial(n)
def expo(x,n=80):
    y=sum(term(x,i) for i in range(n+1))
    return (y+term(x,n+1),y)
def loc(lo,hi,poly):
    # For a nonnegative polynomial on [lo,hi], integrate exponential
    # Taylor enclosures against it. Coefficients in ascending order.
    def coef(j):
        return term(1,j)*sum(a*(Q(hi)**(i+j+1)-Q(lo)**(i+j+1))/(i+j+1) for i,a in enumerate(poly))
    v=sum(coef(j) for j in range(81))
    return v+coef(81),v
s=[Q(0),Q(0),Q(1,2),-Q(1,2),Q(1,8)]
p=[Q(0)]*4+[Q(1,24)]
v=[Q(0)]*3+[-Q(1),Q(1,2)]
a,b=loc(0,1,s)
c,d=loc(0,2,p)
assert a>Q('.1852')**2 and 2*b<Q('.262')**2
assert c>Q('.2294')**2 and 24*d<Q('1.125')**2
assert loc(2,3,s)[0]>Q('.14')**2
assert loc(3,7,v)[0]**2>48*Q('.62')**2
print('Coulomb window norms and overlap verified')
gap=Q(3,8)
K=-Q(3,2)+Q(7,2)*expo(Q('.8'))[0]
assert K>Q('.0726')
D=Q('.02')
k=Q('.0726')
assert D*k-D**2*Q(8,15)/(gap-D) > Q('.0005')
for err,U,V in [(Q('.0005'),Q('.126'),Q('.085'))]:
    assert 1-err/gap-2*err/Q(5,72)>(1-U*U/2)**2
    assert 1-err/Q(5,72)>(1-V*V/2)**2
    print('error',err,'norm errors below',U,V)
assert 3*(Q('.1852')-Q('.126'))**2>Q('.100')**2
assert Q(5,32)*(Q('.2294')-Q('.085'))**2>Q('.055')**2
assert 1+2*(-Q('.1245'))+4*D<1
t=Q('.4')
factor=lambda x: Q(1,2)-x/2+x*x/8
delta=Q('3e-11')
M=Q('2e-8')
assert delta < Q('.1')*Q('.055')*factor(t)*M
assert 49*delta < Q('4e-9')*(Q('.62')-Q('.126')-Q('.085'))
mid=Q('1.3e-7')
assert M/t**2+Q('4e-9')<mid
small=Q('.00015')
assert M<(small-4*mid)**2
eta=Q('.00077')
assert (eta-mid)*(Q(2,3)-D/2)>Q('.0005')
print('core truncated moment below',M,'middle charge below',mid,'halo below',eta)
for g,d,B,c,L in [
        ('.374','1.4e-8','1.415','0','.0037'),
        ('.068','2e-9','.5','.004','.016'),
        ('.068','2e-9','.29','0','.005')]:
    g,d,B,c,L=map(Q,(g,d,B,c,L))
    assert (Q('.995')*g-Q('.01'))*L**2>eta*B*L+50*d+c*c/2
    print('orthogonal amplitude below',L)
assert 8*expo(Q(2))[0]>1 and 4*expo(Q(4,3))[0]>1
assert 8*(small+2*eta+Q('.0005'))<Q('.018')
assert Q(4,3)*(small+4*eta+Q('.002'))<Q('.007')
assert Q('.1852')-Q('.017')>Q('.61')*(Q('.262')+Q('.018')*Q('.58'))
assert Q('.2294')-Q('.006')>Q('.19')*(Q('1.125')+3*Q('.007'))
assert 12*52900**2*delta>1
assert M/Q('.04')**2+mid+eta<Q('.001')
assert Q(27,125)*Q('.999')**5*Q('2.817')**2>Q('1.70')
lower=12*Q('.61')*Q('.19')*factor(Q('.04'))*Q('1.70')
assert lower>Q('1.13')
print('conditional squared-radius floor in fm^2',lower)
