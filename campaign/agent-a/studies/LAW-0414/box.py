"""Outward arithmetic on the full rectangle of charged inputs. No fit."""
from flint import arb,acb,ctx
import z3 as z
from data import raw,err
ctx.prec=160
p=(arb('513974356.2636227').log()/arb(10).log()-7)/2
def y(i,k=5):
    def value(M):
        return arb(str(M[i,0]))*(1-p)+arb(str(M[i,1]))*p
    return (value(raw)+arb(0,k)*value(err))*arb(10)**[-6,-5,-4,-3,-2,0,0,-2,-3,0][i]
def check(lo,v,hi,name):
    print(name,float(v.lower()),float(v.upper()))
    assert v>arb(str(lo)) and v<arb(str(hi))
u,d,s,c,b,t,A,B,C,F=[y(i) for i in range(10)]
r1=A.cos()*C.cos()
r3=B.cos()*C.cos()
X=A.cos()*B.cos()-A.sin()*B.sin()*C.sin()*F.cos()
Y=-A.sin()*B.sin()*C.sin()*F.sin()
r2=(X**2+Y**2).sqrt()
beta=(Y/X).atan()
P=u/c*(1-(c/t)**2)/(1-(u/t)**2)
Q=c/t*(1-(u/c)**2)/(1-(u/t)**2)
assert P>0 and Q>0 and P<.01 and Q<.01 and u/c<.01 and c/t<.01
assert all(r>.9 for r in [r1,r2,r3]) and abs(beta)<.0001
rho=arb(0,.001)
for _ in range(7):
    rho=r2*(beta+(P*rho/r1).asin()+(Q*rho/r3).asin()).sin()
check(-.00006,rho,-.00001,'imaginary centre')
v=[acb((r**2-i**2).sqrt(),i) for r,i in zip([r1,r2,r3],[-P*rho,rho,-Q*rho])]
a=acb(0);b0=acb(0)
for i,x in enumerate([u,c,t]):
    for j,w in enumerate([d,s,b]):
        h=v[i]*v[j]-(0 if i==j else v[3-i-j].conjugate())
        a+=h*w/x
        b0+=h.conjugate()*x/w
check(1.59,a.imag+b0.imag,3.60,'leak slope')
r=d*s*b/(u*c*t)
# theta/e via arctan(y/x)/e bounded by positive ratio of atan to argument.
e=arb(0,'0.000001')
g=a+e*r*(b0+e)
h=b0+e*(a+e)/r
def per(g):
    assert 1+e*g.real>.98
    w=g.imag/(1+e*g.real)
    assert abs(e*w)<.001
    return w*(1+arb(0,'0.000001'))
check(1.59,per(g)+per(h),3.60,'theta / epsilon, primary')
vtd=A.sin()*B.sin()-A.cos()*B.cos()*C.sin()*F.cos()
V2=vtd**2+(A.cos()*B.cos()*C.sin()*F.sin())**2
check(2.86,V2/C.sin()**2,9.41,'right to left ub intensity')
def verify(label,*conds):
    solver=z.Solver()
    solver.add(*conds)
    print(label,solver.check())
    assert solver.check()==z.unsat
x,y0=z.Reals('x y')
verify('opposite chiral predictions from identical inputs',x==y0,x==-y0,x!=0)
i,j,k=z.Reals('i j k')
verify('positive real product',i>0,j>0,i*j<=0)
# Prove cubic sign brackets after dividing by positive scales.
a1,a2=z.Reals('a1 a2')
verify('p(2u) bound',a1>0,a1<.01,a2>0,a2<.01,2*.89-1-4*a1*(1+a2+a1*a2)<=0)
verify('p(t/2) bound',a1>0,a1<.01,a2>0,a2<.01,.5-.89+2*(a2+a1*a2+a1*a2**2)>=0)
