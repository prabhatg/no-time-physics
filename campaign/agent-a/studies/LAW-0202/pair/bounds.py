from math import comb
from fractions import Fraction as F
import z3 as z
def test(label,*cs):
 q=z.SolverFor('QF_NRA')
 q.add(*cs)
 v=q.check()
 assert v==z.unsat
 print(label,v)
l,r,j,b,x,u,p,k,a,q=z.Reals("l r j b x u p k a q")
# return integral for l>=256. sqrt(l)*exp(-11l/96) <=1/20
test('tail',l>=256,r>0,r*r==l,x==11*l/96,20*r>x*x/2)
test('Gaussian',p>=3,x>=0,x*x*11*p==24, x+1/20>1)
test('return',x>0,x<=1,2*x**4>2)
test('turn',a>=0,16*a<=1,q==1-3*(1-a)/8,3*q>2)
test('geometric tilt',r>=512,0<=x,x<=1/1000000,(r+1)**3>(1+F(1,100))*r**3)
test('length',l>=512,k<=6, (l+1)*l*100>103*(l-k)**2)
test('two costs',a>0,b>a,x<=a, x>=b)
# p_2k(0) by 4D return counts from two 2D walks.
N=512
returning=[F(sum(comb(2*n,2*j)*comb(2*j,j)**2*comb(2*(n-j),n-j)**2 for j in range(n+1)),8**(2*n)) for n in range(N//2+1)]
assert returning[:3]==[1,F(1,8),F(168,4096)]
def up(y):return (10**8*y).__ceil__()
R=512
T=2**50
# a<=2^-20, E<=3. exp(3aR) <=1/(1-3aR).
a=F(1,2**20)
# C>=1e-9, d=C/(2a²)>500. exp(-d)<10^-10.
assert F(1,2*10**9*a*a)>500 and 500**5>120*10**10
eps=F(1,10**10)
# far shells r>=R, group by floor(r/4), entries successive ratio <= 3/4
assert (1+F(4,R))**3*F(2,3)/(1-12*a)<F(3,4)
far=4*4*80*(R+3)**3*F(2,3)**(R//4)/(1-3*a*(R+3))
long=2*(2*R+1)**4*F(1,8)*F(2,T//2) # second free line bounded by one
print('far, long',up(far),up(long))
for row in open('classes.log'):
 k,num,den,_=row.split()
 k=int(k);alpha=F(int(num),int(den))+eps
 # Each split of the stitched path gives a term <= this conditional bound.
 short=sum((2*i+1)*min(p,alpha*returning[i-k//2]) if 2*i>=k else (2*i+1)*p for i,p in enumerate(returning))/64
 # dyadic harmonic sum over even lengths. sum 1/l <= 1/2 per block
 medium=F(103,100)*2*alpha*F(50-9,2)/64
 total=far+(long+short+medium)/(1-3*a*R)
 print(k,up(short),up(medium),up(total),int(total<F(146,1000)))
 if k==6:assert total<F(146,1000)
