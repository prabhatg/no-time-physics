from virtual import *
from sympy import together, symbols, cancel as simp, diff, atanh
from flint import arb, ctx
ctx.prec=170
def cancel(x): return simp(together(x))

# Rational parametrization of both angle and rapidity. External spinors
# exclude factors sqrt(E+1), restored as E+1. Projector normalization
# 1/sqrt(2) deferred until multiplication of the two amplitudes.
r,z=symbols('r z',real=True)
E=(1+r*r)/(1-r*r)
P=2*r/(1-r*r)
x=(1-z*z)/(1+z*z)
y=2*z/(1+z*z)
b=P/E
p=Matrix([-E,0,0,P])
k=Matrix([E,E*y,0,E*x])
l=Matrix([E,-E*y,0,-E*x])
f=p+k+l
u=(-r*sigma[2]).col_join(eye(2))
bar=eye(2).row_join(-r*sigma[2])
pol=[Matrix([0,x,0,-y]), Matrix([0,0,1,0])]
X=(k.T*G*l)[0]*G-l*k.T
def project(D):
    return (E+1)*trace(sigma[2]*bar*D*u)/2
assert cancel(project(Id)+2*P)==0
assert all(cancel(v)==0 for v in list((slash(p)-Id)*u)+list(bar*(slash(f)-Id)))
for i,a in enumerate(pol):
    for j,h in enumerate(pol):
        scalar=-2*(a.T*G*h)[0]
        D=zeros(4)
        for q,w,c,d in ((k,l,a,h),(l,k,h,a)):
            v=p+q
            den=cancel(sq(v)-1)
            scalar+=(c.T*G*(2*p+q))[0]*(d.T*G*(2*v+w))[0]/den
            D+=slash(d)*(slash(v)+Id)*slash(c)/den
        assert cancel(scalar-(2-4*b*b*a[3]**2/(1-b*b*x*x))*int(i==j))==0
        assert cancel(project(D)+2*P/E**2*(x*x+2*a[3]**2)/(1-b*b*x*x)*int(i==j))==0
        assert cancel((a.T*G*X*G*h)[0]+2*E**2*int(i==j))==0
print('exact tensor check in linear polarization and Cartesian spin basis')
w,v=symbols('w v',positive=True)
d=1-v*v*w*w
assert cancel(diff(atanh(v*w)/v,w)-1/d)==0
assert cancel(diff((w/d+atanh(v*w)/v)/2,w)-1/d**2)==0
# Spin projection C0 = 8 P²/E⁴ * <[ (2-x²)² + x⁴ ] / D²>
# <x²/D²>=(I2-I1)/b², <x⁴/D²>=(I2-2I1+1)/b⁴.
for t in [arb(25)/4,arb(9)]:
    v2=1-4/t
    a=4/t
    p2=t/4-1
    I1=v2.sqrt().atanh()/v2.sqrt()
    I2=(I1+1/a)/2
    C=8-16*a*I1+16*a*a*I2
    H=8*p2*a*a*(4*I2-4*(I2-I1)/v2+2*(I2-2*I1+1)/v2**2)
    print('t',t.str(6))
    for lam in [arb(0),arb(1)/100]:
        c=-t*(t+1)*lam/2
        for name,base,delta,own in [('scalar',C,4*c*a*I1,2*c**2),('spin',H,16*c*p2*a*I1,16*p2*c**2)]:
            mixed=base+delta
            annihilation=base+2*delta+own
            assert base>0 and annihilation>0
            if lam>0:
                assert delta<0 and annihilation<base and mixed*mixed<base*annihilation
            else:
                assert delta==0
            print(name,'baseline, mixed, A-square, mixed change, change/(16 pi)', *(q.str(15) for q in [base,mixed,annihilation,delta,delta/(16*arb.pi())]))
            ratio=annihilation/base
            sigma=annihilation/(32*arb.pi()*t*v2.sqrt())
            print('m^2 sigma/e_A^4, ratio to minimal',sigma.str(15),ratio.str(15))
