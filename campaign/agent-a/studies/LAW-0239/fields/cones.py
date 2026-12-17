"""Principal modes of minimal scalar matter after the four-form constraint."""
import sympy as s
import z3 as z
K,X,V,q=s.symbols("K X V q",positive=True)
U=K+V
D=3*K*q-U
w=s.sqrt(q)
P=w*X-q*V+K*(q-1)**2/2
def zero(x):
    x=s.factor(x)
    assert x==0,x
on={X:2*w*(U-K*q)}
Pq=s.diff(P,q)
zero(Pq.subs(on))
h=s.diff(Pq,q).subs(on)
zero(h-D/(2*q))
Pxx=-s.diff(Pq,X)**2/h
zero(Pxx+1/(2*D))
Px=s.diff(P,X)
I=(Px+2*X*Pxx).subs(on)
zero(I-w*(5*K*q-3*U)/D)
zero((Px/I).subs(V,0)-(3*q-1)/(5*q-3))
# massive potential and conformal four-dimensional Maxwell density
zero(q*(1/s.sqrt(q))**2-1)
rho=s.Symbol("rho")
E=rho-rho*rho*5/(8*K)
Pi=rho-rho*rho*3/(8*K)
zero((s.diff(Pi,rho)/s.diff(E,rho)).subs(rho,2*K*(1-q))-(3*q-1)/(5*q-3))
print('Flux, Schur derivative, scalar/fluid and Maxwell identities verified')
print('q, X/K, inertia over sqrt(q), axial squared speed, fractional arrival shift')
for a in [s.Integer(1),s.Rational(99,100),s.Rational(3,4),s.Rational(3,5),s.Rational(1,2),s.Rational(1,4),s.Rational(5,4)]:
    kin=s.cancel(I/w).subs({V:0,q:a})
    c2=1/kin if a<=1 else kin
    print(a,round(float(2*s.sqrt(a)*(1-a)),10),kin,(c2 if kin!=0 else "pole"),
          round(float(1/s.sqrt(c2)-1),10) if kin>0 else 'undefined')
# Two fields, independent kinetic directions, pure temporal and pure spatial gradients
a,b,u,v,t,k=s.symbols('a b u v t k',real=True)
eta=k**2-t**2
e=s.Matrix([a*t,b*k])
M=w*eta*s.eye(2)-Pxx*e*e.T
zero(M.det()-w*eta*(w*eta-Pxx*e.dot(e)))
# Derive the same matrix from varying q and scalar derivatives before elimination
r=s.Symbol('r')
dQ=s.Symbol('dQ')
Q=q+r*dQ
XX=X+r*(u*a*t+v*b*k)-r**2*(u**2+v**2)*eta/2
L=P.subs({q:Q,X:XX})
L2=s.diff(L,r,2).subs(r,0).subs(on)
zero(L2-h*dQ**2-(a*t*u+b*k*v)*dQ/w+w*eta*(u**2+v**2))
uvec=s.Matrix([u,v])
zero(L2.subs(dQ,-(a*t*u+b*k*v)/(2*w*h))+(uvec.T*M*uvec)[0])
print('Two-field direct quadratic action and principal factorization verified')
for e in [s.Rational(1,100),s.Rational(1,2),s.Integer(1),s.Integer(2)]:
    print('trace-balanced a^2=b^2=4K times',e,'inertia',1-e,'c^2',((1+e)/(1-e) if e!=1 else "pole"))
# Off-shell low-field expansion at the vacuum, q perturbation solved to linear order
S,T=s.symbols('S T')
low=P.subs({q:1+r*(V-X/2)/K,X:r*X,V:r*V}).series(r,0,3).removeO()
zero(low-r*(X-V)+r*r*(X/2-V)**2/(2*K))
m=s.Symbol('m',positive=True)
A=-( (S-2*m**2)**2+(T-2*m**2)**2+(4*m**2-S-T-2*m**2)**2 )/(16*K)
zero(s.diff(A.subs(T,0),S,2)+1/(4*K))
zero(s.integrate(A.subs({m:0,T:-S*(1-u)/2}),(u,-1,1))/(32*s.pi)+5*S**2/(768*s.pi*K))
print('Forward four-derivative contact and J=0 projection verified')
# Generic s(q) and F(q) around flat vacuum, s0=1.
kappa,j,l=s.symbols('kappa j l',real=True)
x=1+j*r+l*r*r/2
F=kappa*r*r/2
R=2*s.diff(F,r)/(x*s.diff(x,r))
Ed=x*x*R-F
Pd=F
cd=s.cancel(s.diff(Pd,r)/s.diff(Ed,r))
zero(s.cancel(cd/R).subs(r,0)-j*j/(4*kappa))
y=s.Symbol('y')
aux=(x*y+F).subs(r,-j*y/kappa)
zero(s.diff(aux,y,2).subs(y,0)+j*j/kappa)
print('General conformal dust compressibility and scalar signs verified')
def check(name,*eqs,expected=z.unsat):
    sl=z.SolverFor('QF_NRA')
    sl.add(*eqs)
    answer=sl.check()
    print(name,answer)
    assert answer==expected
q,K,V,U,r,h,j,b,c,e,d=z.Reals('q K V U r h j b c e d')
base=[K>0,V>=0,U==K+V,q>0]
check('time cone violation unavoidable',*base,K*q<U,5*K*q>3*U,c*(5*K*q-3*U)==3*K*q-U,c<=1)
check('time inertia sign below threshold',*base,5*K*q<3*U,3*K*q>U,h*(3*K*q-U)==5*K*q-3*U,h>=0)
check('space gradient axial cone excess',*base,K*q>U,c*(3*K*q-U)==5*K*q-3*U,c<=1)
check('lower disconnected time branch',*base,3*K*q<U,c*(5*K*q-3*U)==3*K*q-U,z.Or(c<=0,c>=1))
check('balanced luminal response impossible',e>0,e<1,c*(1-e)==1+e,c<=1)
check('balanced gradient instability',e==2,c*(1-e)==1+e,c<0,expected=z.sat)
check('opposite sign timelike scalar control',K<0,V==0,q>1,c*(5*q-3)==3*q-1,c>0,c<1,expected=z.sat)
check('negative stiffness dust',K<0,r>0,r< -K,q==1+r/(4*K),d*(16*q*K+3*r)==r,d>=0)
check('smooth universal conformal conflict',j!=0,K!=0,4*K*d==j*j,K*b== -j*j,d>=0,b>=0)
check('constant first-order coupling exception',j==0,K==1,4*K*d==j*j,K*b== -j*j,d>=0,b>=0,expected=z.sat)
check('bare local repair',K>0,b*K==2*j*j,j!=0,b*K-j*j>0,expected=z.sat)
