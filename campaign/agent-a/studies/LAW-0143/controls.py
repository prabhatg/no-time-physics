"""Falsifiers, special tides, angle ambiguity and asymptotic delay."""
import sympy as s
x,y,z,b,t,w,q,d,h=s.symbols('x y z b t w q d h',real=True)
T=s.diag(x,y,-x-y)
u=2*s.trace(T*T)/3
v=s.trace(T**3)
def check(a):assert s.cancel(a)==0,s.factor(a)
check(u**3-16*v*v/9-16*(x-y)**2*(2*x+y)**2*(x+2*y)**2/27)
P=z**3-(1+3*b)*t*z-4*b*q
check(s.discriminant(P,z)-(3*b-2)**2*(12*b+1)*t**3-243*b*b*(t**3-16*q*q/9))
print('discriminant identity, coalescence b=2/3 on nonzero axial tides')
check(s.diff(b*b/(1+3*b)**3,b)-b*(2-3*b)/(1+3*b)**4)
print('scale-free inverse injective up to 2/3')
# Generic cyclic block, factor sqrt(3) from a coupling
k=-x-y;D=x-y
M=s.Matrix([[k,-D/s.sqrt(3),s.sqrt(3)*w*k],[-D/s.sqrt(3),-k,h*D],[s.sqrt(3)*w*k,h*D,0]])
check(M.det()-k*(3*w*w*k**2-(h*h+2*w*h)*D**2))
check(M.det().subs(h,w)-4*w*w*v)
print('cyclic determinant fixes relative sign at fixed norms')
# Small angles and finite-angle imitation
for c in [-s.Rational(1,2),s.Rational(3,2)]:
    diag=[1,-1,0]; probs=[];trace=[]
    for i,j,k in [(1,2,0),(2,0,1),(0,1,2)]:
        m=(diag[i]-diag[j])**2/s.Integer(3)
        rate=((1-2*c)*diag[k]/2)**2+m
        assert rate==s.Rational(4,3)
        probs.append(m/rate);trace.append((-1-2*c)*diag[k])
    print('c2',c,'finite weights',probs,'traces',trace)
# R_ uiuj = - Hessian(H)/2, source H=h/r. Differentiate before fixing impact axis.
H=h/s.sqrt(x*x+y*y+z*z)
A=-s.hessian(H,[x,y,z])/2
L=s.symbols('L',positive=True)
assert s.simplify(A.subs({x:L,y:0,z:0})-h*s.diag(-2,1,1)/(2*L**3))==s.zeros(3)
for sign in [-1,1]:
    print('minimal delay / Einstein',s.factor((h/(2*L)-2*sign*d*h/L**3)/(h/(2*L))))
