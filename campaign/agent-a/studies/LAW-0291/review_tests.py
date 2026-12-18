"""Independent arithmetic for cross-block attacks. No use of earlier trial files."""
from fractions import Fraction as Q
from flint import arb as A,ctx
from itertools import product
ctx.prec=200
C=Q('.065203837921548')
D=Q('.15678529349682')
R=Q('.0868185')/Q('.0345132')
print('0192-0211 two-scale error %.9f'%((R-D/C)/(R+D/C)))
# Displace both tabulated gravity readings by 1 unit in the last place against the claim.
Rlo=Q('.0868184')/Q('.0345133')
assert (Rlo-Q('2.40455'))/(Rlo+Q('2.40455'))>Q('.0223')
ts=[Q(1,4),Q(1,2),Q(1)]
def response(n):
    return sum(j*max(0,1-2*t)**Q(3,2) for j,t in zip(n,ts))
a,b=[2,1,5],[1,6,1]
for n in (a,b):
    assert sum(n)==8 and sum(j/t**2 for j,t in zip(n,ts))==41
    assert all(j*Q(1,j)==1 for j in n)
assert a[0]-b[0]==1 and ts[1]==Q(1,2)
print('0212-0231 weak=41 normalized cut difference %.9f'%(response(a)-response(b)))
H=[Q(1),Q(1,4)]
def ratio(G):
    def x(t,s):return sum(1/(1+h*t+g*s) for h,g in zip(H,G))
    t=-Q(1,2)
    return x(t,1)*x(0,0)/(x(t,0)*x(0,1))
G=[h/4 for h in H]
r,s=ratio(G),ratio(G[::-1])
assert s/r==Q(10,9)
print('0232-0251 response ratios',r,s,s/r)
w=[-1,3,-3,1]
assert [sum(v*Q(i,3)**j for i,v in enumerate(w)) for j in range(4)]==[0,0,0,Q(2,9)]
print('0252-0271 four-background GeV² from rounded midpoint',(2*A('266.124')*(A(4)/3).log()/A(2).log()).str(12))
p=Q('.369502')
base={x:p**sum(x)*(1-p)**(4-sum(x)) for x in product([0,1],repeat=4)}
lo=-min(v for x,v in base.items() if sum(x)%2==0)
hi=min(v for x,v in base.items() if sum(x)%2)
for d in (lo,hi):
    prob={x:v+(-1)**sum(x)*d for x,v in base.items()}
    assert min(prob.values())==0
    for x in prob:
        for i in range(4):
            y=(*x[:i],1-x[i],*x[i+1:])
            assert prob[x]+prob[y]==base[x]+base[y]
assert p**4+lo==0 and p**4+hi==p**3
print('0272-0291 independent triple cap %.10f'%p**3)
for label,h in [('A',Q(78,95)),('B',Q(9,11))]:
    print('minimax error',label,(1-h)/(1+h))
print('B finite grid')
for n in (1,2,3,5,11):
    slope,j=min((2*(Q(3,4)*j*j+Q(9,10)*(n-j)**2)/n**2,j) for j in range(n+1))
    print(n,j,slope)
