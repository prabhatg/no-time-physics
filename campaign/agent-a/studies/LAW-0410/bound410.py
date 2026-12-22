"""Exact witnesses, no RG evolution or fits."""
from sympy import Matrix, Rational as Q, diag, I, eye, simplify
r=Q(1,5)
H=diag(1,2,7)
A=Matrix([[0,1,I],[-1,0,2],[-I,-2,0]])
U,D=H+r*A,r*H+A
assert D.T*(1-r*r)==2*r*U-(1+r*r)*D
L,M=U*U.H,D*D.H
J=simplify((L*M-M*L).det())
assert J!=0 and J.conjugate()==-J
print("det commutator",J)
# exact saturation q=0
H=diag(2,-2,20)
A=Matrix([[0,1,0],[-1,0,0],[0,0,0]])
U,D=H+r*A,r*H+A
u,c,t=sorted(U.singular_values())
d,s,b=sorted(D.singular_values())
print("u c t d s b",u,c,t,d,s,b,"gap",s-d)
assert s-d==r*(c+u) and t==U[2,2] and b==D[2,2]
# equal singulars of Majorana do not forbid mixing
C=Matrix([[Q(3,5),Q(4,5),0],[Q(4,5),-Q(3,5),0],[0,0,1]])
assert C*C.H==eye(3) and C.T==C
Y=diag(10,1,Q(1,10))
m=Y*C*Y
print("m m* offdiagonal", (m*m.H)[0,1])
assert (m*m.H)[0,1]!=0
