import z3 as z
import sympy as s
import itertools
b,t,r,x,u,v=z.Reals('b t r x u v')
def no(name,*args):
    g=z.SolverFor('QF_NRA');g.add(*args);assert g.check()==z.unsat
    print(name,'unsat')
no('negative current',b>0,b<=1,x>=0,r>0,6*r*b+(x-2*r)*b**3<=0)
no('magnetic overspend',r>=0,x>=0,32+4*r+x<=84,4*r+x>52)
no('light shear derivative negative',b>0,b<1,3*b**2<=0)
no('relative gate turn',r>0,x>0,u>=r,t>=x,t*u<r*x)
a,y=s.symbols('a y')
t=a/(1-y*y)
J=2*y*(3-y*y)/3
for F,K in [(t*y**3/6-a*(s.atanh(y)-y)/2,y**3/6),
            (4*((s.atanh(y)-y)*2/3+y**3/9),J/t),
            (2*(s.atanh(y)-y-y**3/3)/3,y**3/(3*t))]:
    assert s.cancel(s.diff(F,y)-K*s.diff(t,y))==0
# positive integral charges up to the magnetic budget
configs=[p for p in itertools.combinations_with_replacement(range(1,4),5) if 6*sum(i*i for i in p)<=52]
assert configs==[(1,1,1,1,1),(1,1,1,1,2)]
print('exact primitives and integer group charges',configs)

p=s.Rational
ms=[p(1,2),1,2,4,8]
ss=[64,0,84,0,2];dd=[0,64,0,11,0]
xx=[p(23,96),0,p(131,504),0,p(1,6)]
c=[i-2*j for i,j in zip(ss,dd)]
w=[(1-6*h)*i+j for i,j,h in zip(ss,dd,xx)]
def mom(row,k,p=0):return sum(i*m**k*(j-1)**p for j,(i,m) in enumerate(zip(row,ms)))
assert [mom(c,0),mom(c,1),mom(c,2),mom(c,2,1),mom(w,0),mom(w,1),mom(w,1,1)]==[0,0,0,0,0,0,8]
assert sum(ss)+4*sum(dd)==450
for D,S in [(5,10),(5,13),(8,16)]:
    h=32+4*D+S
    assert h<=ss[2] and 450-h+4*(3+p(3*(3*4+3),9))+4*D+S==450
print('flat, curvature and magnetic ledgers')
zv=s.symbols('zv')
Q=a/(zv**2-1)
F=2*(s.atanh(y)-zv*s.atanh(y/zv))
H=zv**2*F-(zv**2-1)*2*(s.atanh(y)-y)
for P,j in [(F,1),(H,3)]:
    assert s.cancel(s.diff(P,y)-y**j/(t+Q)*s.diff(t,y))==0
print('finite Q primitives')
