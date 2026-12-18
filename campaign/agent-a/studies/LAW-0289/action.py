"""Normal Hamiltonian matter flux, heavy poles, improved cone test, and entrainment."""
import sympy as s
f,g,m,G,v,w,u,x,y,z,k,r,t,b=s.symbols('f gamma m Delta v w u x y z k r t b')
# Tangential contractions x,y,z in one direction. The rest are independent.
R,S=s.symbols('R S')
A=x*y+R-u*v
B=x*z+S-u*w
L=(f*(u*u-x*x)+v*v-y*y+w*w-z*z)/2-g*A*B
mom=[s.diff(L,a) for a in (u,v,w)]
flux=-sum(a*s.diff(L,c) for a,c in zip((u,v,w),(x,y,z)))
assert s.expand(flux-sum(p*c for p,c in zip(mom,(x,y,z))))==0
assert s.expand(mom[0]-(f*u+g*(v*B+w*A)))==0
print('matter flux residual 0, shift and Legendre current verified')
print('rod kinetic entry',s.factor(s.diff(L,u,2)))
p=s.Matrix([x,y,z])
D=s.sqrt(G**2+4*g**2*sum(a**4 for a in p))
E2=m+p.dot(p)+(G-D)/2
assert s.simplify(x-s.diff(E2,x)/2-2*g**2*x**3/D)==0
W=s.zeros(4)
W[1:,1:]=s.eye(3)*G
for i,a in enumerate(p):W[0,i+1]=W[i+1,0]=g*a*a
assert s.expand((W-t*s.eye(4)).det()-(G-t)**2*(t**2-G*t-g**2*sum(a**4 for a in p)))==0
print('4 by 4 determinant and current verified')
# For a time-dependent uniform shift, use the implicit pole equation
e=s.symbols('e')
defect=e**2-m-p.dot(p)
poly=defect*(defect-G)-g**2*((x+u*e)**4+y**4+z**4)
assert s.simplify((-s.diff(poly,u)/s.diff(poly,e)).subs(u,0).subs(e**2,E2)+2*g**2*x**3/D)==0
print('dE/du shift verified')
delta=2*g**2*k**3*(7/s.sqrt(G**2+4*g**2*17*k**4)-1/s.sqrt(G**2+4*g**2*k**4))
print('rod out-in',s.series(delta.subs({G:3,g:s.Rational(1,2)}),k,0,10))
# K of subluminal rival: a=3/4, b=1/2, g²=1/12 and Delta=1
K=s.Matrix([[s.Rational(3,4),1/s.sqrt(12)],[1/s.sqrt(12),s.Rational(1,2)]])
assert K.is_positive_definite and (s.eye(2)-K).is_positive_definite
print('sub-luminal control det(K),det(I-K)',K.det(),(s.eye(2)-K).det())
# Sign of entrainment checked by the Legendre energy for rod velocity u and Y gradient y
l=s.Symbol('l')
Le=f*u**2/2+b*(v**2-y**2)/2+l*(y-u)**2/2
assert s.expand(2*(u*Le.diff(u)+v*Le.diff(v)-Le)-((f+l)*u**2+b*v**2+(b-l)*y**2))==0
print('entrainment energy positive for 0<l<b and f>0')
