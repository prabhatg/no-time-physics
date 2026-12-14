"""General backgrounds and discriminators in the local effective action."""
import sympy as s
from itertools import product
import csv
Q=s.Rational
I=s.I
E,B,A,H,S,P,T,X,w=s.symbols('E B A H S P T X w',real=True)
R=E**2+B**2
D=1-2*S/T-P**2/T**2
F=-T*s.sqrt(D)
def zero(x):assert s.factor(x)==0,x
u=s.Matrix([-B,E]);v=s.Matrix([E,B])
U=u*u.T;V=v*v.T
eye=s.eye(2)
def check(mat):
    for e in mat:zero(e)
check(U+V-R*eye)
C=s.Matrix([[H,A*P],[A*P,H-2*S*A]])
subs={P:E*B,S:(E*E-B*B)/2}
check(R*C.subs(subs)-(H-E**2*A)*U-(H+B**2*A)*V)
K=s.hessian(F,(S,P))
bi={H:F-P*F.diff(P),A:F.diff(S)}
check(K*C.subs(bi)+F.diff(S)**2*eye)
zero(C.subs(bi).det()-T**2)
# Normal velocity follows directly from metric variations. Embedding along one extra coordinate.
t,l,r=s.symbols('t l r')
eta=s.diag(-1,1,1,1)
p=s.Matrix([l,r,0,0])
g=eta+t*p*p.T
f=s.Matrix([[0,0,0,-E],[0,0,B,0],[0,-B,0,0],[E,0,0,0]])
Y=g.inv()*f
dS=(s.trace(Y*Y)/4).diff(t).subs(t,0)
zero(dS-(E**2*l*l+B**2*r*r)/2)
zero((-g.det()).diff(t).subs(t,0)-(r*r-l*l))
# Gauge perturbation rank lemma, Hessian in physical polarizations.
y,z,h11,h12,h22=s.symbols("y z h11 h12 h22")
ef=s.Matrix([0,w*y,E+w*z]);bf=s.Matrix([0,-z,B+y])
ds=(ef.dot(ef)-bf.dot(bf))/2-subs[S];dp=ef.dot(bf)-E*B
M=s.Matrix.hstack(u,w*v)
J=s.Matrix([[h11,h12],[h12,h22]])
second=s.hessian(A*ds+h11*ds**2/2+h12*ds*dp+h22*dp**2/2,(y,z)).subs({y:0,z:0})
check(second-A*(w*w-1)*eye-M.T*J*M)
# Ward identity, symbol built directly from 2-form, arbitrary covector and amplitude.
ks=s.Matrix(s.symbols('k:4'));amp=s.Matrix(s.symbols('a:4'))
check((ks*amp.T-amp*ks.T).subs(dict(zip(amp,amp+t*ks)))-(ks*amp.T-amp*ks.T))
# Pure magnetic equation of state
U0=s.Function('U')(S); rho=-U0;pressure=U0-2*S*U0.diff(S)
zero(pressure.diff(S)/rho.diff(S)-(1+2*S*U0.diff(S,2)/U0.diff(S)))
zero((-F*(F-2*S*F.diff(S))+T**2).subs(P,0))
print("mixed-background block, Ward identity, inverse Hessian and mechanical derivative verified")

# Real Clifford convention (-+++). Each 2 by 2 Weyl block is tested separately.
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
def sigma(v,sign):
    return I*(v[0]*eye+sign*sum((v[i+1]*pauli[i] for i in range(3)),s.zeros(2)))
with open('kappa.csv','w') as out:
    tab=csv.writer(out,lineterminator='\n')
    tab.writerow("field covector q det_Q det_QT det_chiral".split())
    for i,(e,b,c) in enumerate([(0,0,0),(0,Q(3,4),0),(Q(3,5),Q(3,4),0),(Q(1,4),Q(1,3),Q(-2,7))]):
        f0=f.subs({E:e,B:b})
        f0[0,1]=c; f0[1,0]=-c
        q=(eta+f0).inv()
        G=eta-f0*eta*f0
        for j,k in enumerate([s.Matrix(v) for v in [(Q(4,5),1,0,0),(Q(16,25),1,0,0),(1,0,0,1),(2,-1,3,4)]]):
            a=(k.T*G.inv()*k)[0]
            row=[]
            for X1,X2 in [(q,q),(q.T,q.T),(q,q.T)]:
                left=sigma(X1*k,1);right=sigma(X2*k,-1)
                assert left.det()==right.det()==a
                op=s.BlockMatrix([[s.zeros(2),left],[right,s.zeros(2)]]).as_explicit()
                assert op.det()==a*a
                if X1==X2:check(op*op-a*s.eye(4))
                row.append(op.det())
            tab.writerow([i,j,a,*row])
assert (eta+f.subs({E:1,B:0})).det()==0
print('16 rational cases, both index conventions and chiral toy')
P0=X-X**2+X**3/3
for z0 in (0,Q(1,5),Q(1,4),1,2):
    print("Euclidean extension X",z0,"eigenvalues",P0.diff(X).subs(X,z0),(P0.diff(X)+2*X*P0.diff(X,2)).subs(X,z0))
