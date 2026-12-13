"""Symbolic identities for the PDE argument and a rank-one-blind rival."""
import sympy as s
from csv import writer
R=s.Rational
def zero(t):
    assert s.factor(t)==0,s.factor(t)
a,b,x,y,k,c=s.symbols('a b x y k c',real=True)
h=s.Function('h')(a,b)
p,q=h.diff(a),h.diff(b)
# Axis equation and scalar simple-wave test in independent jets.
v,w=s.symbols('v w')
F=s.Function('F')
X=(v*v-w*w)/2
scalar=F(X)
char=c*c*scalar.diff(v,2)-2*c*scalar.diff(v,w)+scalar.diff(w,2)
u=s.symbols('u')
A,B,C=[F(u).diff(u,i).subs(u,v*v/2) for i in [1,2,3]]
res=s.simplify((char.diff(w)-c*char.diff(v)).subs(w,0)/c)
zero(res.subs(c*c,A/(A+v*v*B))-v**3*(3*B*B-A*C)/(A+v*v*B))
A0,B0,C0=s.symbols("A0 B0 C0")
zz=c*v+w
# Independent-jet differential operator at fixed c.
H0=(c*c-1)*A0+B0*zz**2
direction=H0.diff(w)-c*H0.diff(v)-zz*(B0*H0.diff(A0)+C0*H0.diff(B0))
zero(A0*direction-(3*B0**2-A0*C0)*zz**3+3*B0*zz*H0)
print('scalar degeneracy identity OK')
# Direct Hessian, two polarizations
V=s.Matrix(s.symbols('v0:2')); W=s.Matrix(s.symbols('w0:2'))
XX=(V.dot(V)-W.dot(W))/2
YY=V.dot(V)*W.dot(W)-V.dot(W)**2
D=1-2*k*XX-k*k*YY
def symbol(L):
    H=s.hessian(L,list(V)+list(W))
    E=(-c*s.eye(2)).col_join(s.eye(2))
    return E.T*H*E/2
base=(1-s.sqrt(D))/k
B0=symbol(base)
U,Z=s.symbols('U Z',positive=True)
diag={V[0]:U,V[1]:0,W[0]:0,W[1]:Z}
for entry in B0.subs(diag).subs(c**2,(1-k*U**2)/(1+k*Z**2)):
    zero(entry)
# Chain rule around perpendicular v,w for arbitrary local two-jet.
P,Q,T,L,M=s.symbols('P Q T L M')
dX=XX-(U**2-Z**2)/2; dY=YY-U**2*Z**2
poly=P*dX+Q*dY+T*dX**2/2+L*dX*dY+M*dY**2/2
J=symbol(poly).subs(diag)
j=poly.subs({V[0]:s.sqrt(a),W[1]:s.sqrt(-b),V[1]:0,W[0]:0})
sub={a:U**2,b:-Z**2}
zero(J[0,0]-((j.diff(a)+2*a*j.diff(a,2)).subs(sub)*c**2-P/2))
zero(J[1,1]-P*c**2/2+(j.diff(b)+2*b*j.diff(b,2)).subs(sub))
zero(J[0,1]-c*U*Z*(2*j.diff(a,b).subs(sub)+Q))
print('arbitrary two-jet principal block OK')
test={**{k:2},U:R(1,2),Z:s.sqrt(R(1,2))}
attack=symbol(base+R(2,9)*YY**2).subs(diag).subs(test).applyfunc(s.factor)
print('rival',attack,'det',s.factor(attack.det()))
zero(attack.det()-R(25,24)*(c*c-R(1,4))*(c*c-R(4,25)))
# Perturbation invisible to all sampled two-jets on chosen invariant support
jet=y*y*((x+R(1,8))**2+(y-R(1,8))**2)**2
for i in range(3):
    for l in range(3-i):
        zero(jet.diff(x,i).diff(y,l).subs({x:-R(1,8),y:R(1,8)}))
# Stress flow
rad=1-2*k*x-k*k*y
H=(1-s.sqrt(rad))/k
zero(2*k*H.diff(k)-(2*x*H.diff(x)+4*y*H.diff(y)-2*H))
# arbitrary two-channel incoming directions, normalized Gram entries
P,Q,Z=s.symbols('P Q Z')
jac=1-k*k*P*Q
U2=(P-2*k*P*Z+k*k*P*P*Q)/jac**2
V2=(Q-2*k*Q*Z+k*k*Q*Q*P)/jac**2
UV=((1+k*k*P*Q)*Z-2*k*P*Q)/jac**2
# phi_u=f-k*P*g over jac; phi_v=g-k*Q*f over jac
xx=2*UV; yy=4*(P*Q-Z**2)/jac**2
root=(1-2*k*Z+k*k*P*Q)/jac
zero(1-2*k*xx-k*k*yy-root**2)
# h, j and longitudinal pressure from derivatives of the action
R0=(1-root)/k
E=(U2+V2+2*UV+k*yy)/root-R0
T=(U2+V2-2*UV-k*yy)/root+R0
mom=(V2-U2)/root
rho=(P+Q+2*k*P*Q)/jac
pres=(P+Q-2*k*P*Q)/jac
flux=(Q-P)/jac
for expr in [E-rho,T-pres,mom-flux,rho-pres-k*(rho*pres-flux**2),rho-pres-4*k*P*Q/jac]:
    zero(expr)
f=s.Matrix([1,0]);g=s.Matrix([0,1])
u=(f-k*P*g)/jac;v=(g-k*Q*f)/jac
A=(v+2*k*(u*V2-v*UV))/root
B=(u+2*k*(v*U2-u*UV))/root
for t in list(k*P*A-B+f)+list(A-k*Q*B-g):zero(t)
print('arbitrary polarization, energy, stress and trace flow OK')
# 3+1 determinant reduction, one neutral scalar plus two transverse gauge modes.
A,B,C,D,E,F=s.symbols('a0 b0 c0 d0 e0 f0')
t=s.symbols('t')
eta=s.diag(-1,1,1,1)
u=s.Matrix([A,D,0,0])
field=s.Matrix([[0,0,B,C],[0,0,E,F],[-B,-E,0,0],[-C,-F,0,0]])
S=s.Matrix([A,B,C]);W=s.Matrix([D,E,F])
zero(-(eta+t*field+t*t*u*u.T).det()-1+t*t*(S.dot(S)-W.dot(W))+t**4*(S.dot(S)*W.dot(W)-S.dot(W)**2))
print('gauge + scalar determinant reduction OK')
with open('cones.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['a','minus_b','cone_squared','transverse','kinetic_1','kinetic_2'])
    for i in range(1,16):
        for l in range(1,33):
            m=R(i,32);n=R(l,32)
            speed=(1-2*m)/(1+2*n)
            coeff=(1-2*m)*(1+2*n)
            t1=(1+2*n)/(1-2*m);t2=1
            # entries twice the half-symbol multiplied by sqrt(radicand)
            assert t1*speed==1 and t2*speed==(1-2*m)/(1+2*n)
            wr.writerow([m,n,speed,speed,t1,t2])
print('480 regular bias examples')
