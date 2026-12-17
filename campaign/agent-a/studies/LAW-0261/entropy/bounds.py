"""Interval checks for the thermodynamic map alone. No ODE validation."""
from flint import arb,ctx
import z3 as z
ctx.prec=160
a=arb
one=a(1)
nu=a(21)/4
b0=nu/(nu+a(11)/2)
cy=a(8)/7*(a(11)/4)**(a(4)/3)
def C(n):
    return cy/2*(2+nu*a(4)/11*(n/3)**(a(3)/4))**(a(4)/3)
def e(b):
    return (1-b)**(a(4)/3)/a(2)**(one/3)+b**(a(4)/3)/nu**(one/3)
def project(b,n):
    return C(n)*(a('.004')*e(b)+a('.0094')/a('106.75')**(one/3))
old=a('.004')*a('7.44720466')+a('.0094')*a('2.85792356')
lo=a('.483')
hi=a('.496')
assert hi < nu/(nu+2)
p=project(hi,a(3));q=project(lo,a('3.044'))
print('reference',old,'bracket',p,q)
assert old-p<a('.001') and q-old<a('.001')
assert p>a('.0563') and q<a('.0571')
print('high temperature axion factors',C(a(3))/a('106.75')**(one/3),C(a('3.044'))/a('106.75')**(one/3))
print('equal share factor', C(a(3))*e(b0))
assert C(a(3))*e(b0)-cy-3< a('1e-30')
assert C(a(3))*e(b0)-cy-3> -a('1e-30')

def run(name,conditions,sat):
    s=z.SolverFor('QF_NRA')
    s.add(*conditions)
    print(s.sexpr().strip())
    result=s.check()
    print(name,result)
    assert result==(z.sat if sat else z.unsat)
    if sat:
        m=s.model()
        assert all(z.is_true(m.eval(f,model_completion=True)) for f in conditions)
        print(sorted((str(a),str(m[a])) for a in m.decls()))
x,y,b,d,h,k,u,t=z.Reals("x y b d h k u t")
fixed=[2*x**3==1-b,21*y**3==4*b,b>=.483,b<=.496]
run("colderPhoton",fixed+[x<=y],False)
run("energyDropsDespiteHeat",[x>y,d>0,3*h>=4*(x-y)*d,h<=0],False)
run("shareAmbiguity",[h>=.0563,h<=.0571,k>=.0563,k<=.0571,h-k>=.001],False)
# Equal initial energy need not imply equal scaled entropy. Two illustrative
# ideal radiation baths g=16 and g=2 relative to the same reference sector.
run("entropyRival",[16*x**4==2*y**4,x>0,y>0,16*x**3!=2*y**3,x==1],True)
run("identity",[16*x**4==2*y**4,x>0,y>0,16*x**3==2*y**3],False)
run("positiveEntropy",[x>0,y>0,d*(x-y)>0,t*x*y==d*(x-y),t<=0],False)
run("heatRival",[x==2,y==1,d==1,t*x*y==d*(x-y),t>0],True)
