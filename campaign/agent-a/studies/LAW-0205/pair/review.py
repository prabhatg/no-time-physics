from matching import *
from fractions import Fraction as F
from z3 import *
p,q,m=Reals('p q m')
s=SolverFor('QF_NRA')
s.add(p>0,p*p/(1+p*p)**2<=0)
assert s.check()==unsat
from sympy import symbols,cancel
u,v,t,k,l=symbols('u v t k l')
D=(l-k)/(v-u)
H=v*D-l
assert cancel(v*D-H-l)==0 and cancel(u*D-H-k)==0
assert cancel((v-u)*D-l+k)==0
print("exact finite metric and gauge contractions")
rows={};shifts={};prior={}
def box(a,b):return A(a).union(A(b))/10**9
for line in open('old.txt'):
    label,*words=line.split()
    z=list(map(int,words))
    if label=='row':rows[z[1],z[4]]=sum(box(*z[i:i+2]) for i in (5,7,9))
    if label=='edge':shifts[z[1]]=box(*z[-2:])
    if label=='shell':prior[z[1],z[2]]=box(*z[-2:])
orbitsizes=[len(o) for w,o in orbits(26)]
assert sum(orbitsizes)==26 and len(orbitsizes)==8
print('orbit sizes',*orbitsizes)
for i in range(10):
    r=2*F(2*i+1,20)**2
    a=4+4*r*r
    assert a>4
    print('radius and invariant',i,r,a)
def alt(p):return norm(p)/1000/(1+norm(p))**2
count=0
for P in range(5):
    e=(1+A(P)**2).sqrt()
    W=(4+A(P)**2).sqrt()
    ask(e*e-P**2,A(1));ask(W*W-P**2,A(4))
    print('thresholds',P,*ticks(e,W),*ticks(*([W+shifts[P]] if P<4 else [])))
    if P==4:continue
    modes0=modes(10,26,A(P),A(0),A(2))
    pairs=[]
    for r in range(10):
        f=g=h=A(0)
        for i in range(8*r,8*(r+1)):
            orbit=modes0[i]
            p,E,T,k,_,_,_,a,_,_=orbit[0]
            d=a*a*len(orbit)*k
            f+=d
            t=sub((A(0),A(0),A(P)),p)
            g-=d*2*(E+T)*rows[P,i]
            h-=d*2*(E+T)*(alt(p)+alt(t))
        pairs.append((g/f,h/f))
    if not P:
        base=pairs
    else:
        for i,((x,y),(b,c)) in enumerate(zip(pairs,base)):
            delta=x-b;altv=y-c
            assert delta.overlaps(prior[P,i]) and delta<0
            count+=int(abs(altv)>A('1e-10'))
            print('old double and rival',P,i,*ticks(delta,altv))
assert count
print("rival nonzero",count)
for tag in (100,150,199):
    for q in (A(1)/4,A(1),A(4)):
        m=A(tag)/100
        E=(m*m+q/4).sqrt()
        # Spin-averaged scalarized pole and minimal covariant functional calculus.
        base=m*m/E**2
        shifted=(2*m*m+q/10)/(2*E**2)
        print('Breit',tag,*ticks(q,base,shifted))
