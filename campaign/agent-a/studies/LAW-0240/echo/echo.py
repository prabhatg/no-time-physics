"""Finite AB and probe D in computational order, occupations 0 and 1."""
import numpy as np
import sympy as s
from scipy.linalg import expm
from flint import arb, ctx
ctx.prec=128
R=s.Rational
K=s.kronecker_product
q=s.Matrix([[0,0],[1,0]])
p=q*q.T
y=s.Matrix([[0,-s.I],[s.I,0]])
e=s.eye(2)
a,b=K(q,e),K(e,q)
na,nb=a*a.T,b*b.T
alpha=s.sqrt((1-1/s.sqrt(5))/2)
beta=(1+s.sqrt(5))*alpha/2
ground=s.Matrix([0,beta,alpha,0])
Eg=1-s.sqrt(5)/2
assert s.simplify(ground.dot(ground))==1
H=na+R(5,2)*na*nb-a*b.T-b*a.T+(na+nb)/2
D=K(s.eye(4),p)/2
V=K(a,q.T)+K(a.T,q)
M=K(H,e)+D+V
Y=K(s.eye(4),y)
g=K(ground,s.Matrix([1,0]))
d=K(-s.I*y,e,e)*g/2
assert (H*ground-Eg*ground).applyfunc(s.simplify)==s.zeros(4,1)
assert set(H.eigenvals())=={Eg,0,1+s.sqrt(5)/2,R(9,2)}
N=K(na+nb,e)+2*D
assert M*N==N*M
U1=M.extract([2,4,1],[2,4,1])
L=M.extract([6,3,5],[6,3,5])-R(5,2)*s.eye(3)
assert set(U1.eigenvals())=={-R(1,2),R(1,2),R(5,2)}
assert M[7,7]==5 and M[0,0]==0
assert L==s.Matrix([[2,1,0],[1,-R(3,2),-1],[0,-1,-R(1,2)]])
assert L**3==R(21,4)*L and (L**2)[:,0]==s.Matrix([5,R(1,2),-1])
bad=L-s.diag(R(3,2),0,0)+s.eye(3)/2
assert bad.det()!=0
print('spectrum, conserved occupation and cubic verified. Earlier centered determinant',bad.det())
S,C=s.symbols('S C',real=True)
lam=s.sqrt(21)/2
u2=-(s.eye(3)-s.I*S*L/lam+(C-1)*L**2/lam**2)
T=s.eye(8)
for j in [2,4,1]:
    T[j,j]=-1
for j,ix in enumerate([6,3,5]):
    for k,iy in enumerate([6,3,5]):
        T[ix,iy]=u2[j,k]
assert T*g==-g
assert s.simplify((((T*g).H*Y*T*d)[0]*2).as_real_imag()[0]+beta**2*S/lam)==0
assert s.simplify((g.T*Y*g)[0])==0
assert s.simplify((g.T*V**2*g)[0]-alpha**2)==0
assert s.simplify((g.T*(Y*M*Y-M)*g)[0]/2)==R(1,4)
assert s.simplify((4*d.T*M*d)[0]-R(9,2)*beta**2)==0
print('pointer derivative, control cost, baseline variance and readout cost verified')
root5=arb(5).sqrt()
bb=(1+1/root5)/2
gap=root5/2-1
slope=-bb*(arb(21).sqrt()*arb.pi()).sin()*2/arb(21).sqrt()
δ=arb(1)/100
floor=(abs(slope)-δ*arb(11)/2)**2
energy=(arb(9)/2+gap)*(1-bb)*δ**2
assert slope>arb('-.305241') and slope<arb('-.305240')
assert slope**2>arb('.09317') and slope**2<arb('.09318')
assert abs(slope)>δ*arb(11)/2 and floor>arb('.0626')
assert energy<arb('.000128') and gap*floor>arb('.00738')
print('Arb I in (.09317,.09318), timing I > .0626, AB excess < .000128, strict local floor > .00738')
A=lambda B:np.array(B,dtype=complex)
M0,H0,O=A(M),A(K(H,e)),A(Y)
g0,d0=A(g).ravel(),A(d).ravel()
def dot(v,B,w):
    return np.vdot(v,B@w).real
print('timing offset, slope, Fisher, AB, D, interaction, projective addition')
for δ in [-.01,-.001,0,.001,.01]:
    mat=expm(-1j*(2*np.pi+δ)*M0)
    v,w=mat@g0,mat@d0
    m=dot(v,O,v)
    slope0=2*dot(v,O,w)
    inc=[dot(v,B,v)-dot(g0,B,g0) for B in [H0,A(D),A(V)]]
    add=dot(v,(O@M0@O-M0)/2,v)
    assert abs(sum(inc))<1e-12 and abs(m)<1e-12
    assert slope0**2>.0626 and inc[0]<.000128
    if δ==0:
        assert max(map(abs,inc))<1e-12 and abs(add-.25)<1e-12
        assert abs(slope0-float(slope))<1e-12
    print(*(format(t if abs(t)>1e-12 else 0,'.9g') for t in (δ,slope0,slope0**2,*inc,add)))
