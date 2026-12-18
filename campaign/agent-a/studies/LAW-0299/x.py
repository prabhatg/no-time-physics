"""Exact integer/interval evaluations conditional on the inputs in x.md."""
from flint import arb as A, ctx
from fractions import Fraction as F
ctx.prec=160
num=[6,3,3,2,1,1]
y=[1,-4,2,-3,6,0]
b=[1,-1,-1,-3,3,3]
x=[(5*i-2*j)//3 for i,j in zip(b,y)]
assert all(5*i-2*j==3*k for i,j,k in zip(b,y,x))
assert x==[1,1,-3,-3,1,5] and all(k%4==1 for k in x)
print('X left',x)
for i,j in [(1,0),(0,1),(1,1),(3,0),(2,1),(1,2),(0,3)]:
    z=sum(n*a**i*d**j for n,a,d in zip(num,x,y))
    assert z==0
    print('trace powers X y',i,j,z)
for u in (y,x):
    assert 2*u[0]+u[1]+u[2]==3*u[0]+u[3]==0
assert 2-1-1==0 and (3+1)%2==0
assert [(k+2*l)%4 for k,l in zip(x,[1,0,0,1,0,0])]==[3,1,1,3,1,1]
assert (-3-2+5)==0 and 2*(-3-2)%4==2*5%4==2
ferm=3*sum(n*a*a for n,a in zip(num,x))
assert ferm==240 and ferm-3*25==165
total=ferm+4
print('SU(3)^3, SU(3)^2 X,y, SU(2)^2 X,y and SU(2) parity pass')
print('fermion charge squares, e+mu branching, N branching',ferm,F(20,total),F(75,total))
pi=A.pi()
Mpl=A('1.2209e19')
g=A('0.10')
gstar=A(112)
def show(*xs): print(*(x.str(10) if isinstance(x,A) else x for x in xs))
show('width ratio',g*g*total/(24*pi))
show('Dirac Yukawa rate proxy at 160 GeV',A('1e-24')*Mpl/(A('1.66')*gstar.sqrt()*160))
for scale in (10**4,10**7):
    v=A(scale)
    m=4*g*v
    Gmu=pi*(v/Mpl)**2
    show('v, M, width GeV, tension, 50 tension',scale,m,m*g*g*total/(24*pi),Gmu,50*Gmu)
    for tag,sq in [('e^c',1),('all_SM_fermions',165),('active_nu_after_EW',75)]:
        dec=(A('1.66')*gstar.sqrt()*pi**3*256*v**4/(2*25*sq*Mpl))**(A(1)/3)
        T=m/25
        show(tag,'formal crossing, rate/H at M/25 and at 1 GeV',dec,(T/dec)**3,1/dec**3)
for a in ('106.75','86.25','61.75'):
    show('gS, delta',a,3*(A('10.75')/A(a))**(A(4)/3))
show('v at tension 1e-17 GeV',Mpl*(A('1e-17')/pi).sqrt())
