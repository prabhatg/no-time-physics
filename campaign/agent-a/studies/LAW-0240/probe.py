"""Exact finite operator identities and finite-duration detector comparison."""
import numpy as np
from scipy.linalg import expm
import sympy as s
from math import sqrt,pi
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
eye=s.eye(2)
k=s.kronecker_product
H=-4*k(X,X)-s.Rational(3,2)*(k(Z,eye)+k(eye,Z))
psi=s.Matrix([2,0,0,1])/s.sqrt(5)
assert H*psi==-5*psi and H.eigenvals()=={-5:1,-4:1,4:1,5:1}
basis=[eye,X,Y,Z]
def rank(B,M):
    return s.Matrix.hstack(*[(U*M-M*U).reshape(len(M),1) for U in B]).rank()
assert rank([k(u,eye) for u in basis],H)==3
assert rank([k(u,v) for u in basis for v in basis],H)==12
print('spectrum -5 -4 4 5. Local commutant dimension 1, global 4')
w=s.Rational(4,5)
A=s.sqrt((1+w)/2)
B=s.sqrt((1-w)/2)
Ks=[k(((A+B)*eye+t*(A-B)*X)/2,eye) for t in [-1,1]]
P=psi*psi.T
dP=-s.I/2*(k(Y,eye)*P-P*k(Y,eye))
check=sum([K.T*K for K in Ks],s.zeros(4))
assert check==s.eye(4)
def read(Ks):
    ps=[s.trace(K*P*K.H) for K in Ks]
    ds=[s.trace(K*dP*K.H) for K in Ks]
    F=sum(b*b/a for a,b in zip(ps,ds))
    E=sum(s.trace((H+5*s.eye(4))*K*P*K.H) for K in Ks)
    eps=1-sum(abs(s.trace(K*P))**2 for K in Ks)
    return F,E,eps
F,E,eps=read(Ks)
D=s.Rational(9,16)
assert (F,E,eps)==(s.Rational(144,625),s.Rational(9,25),s.Rational(1,5))
print('local I energy eps gapFloor',F,E,eps,F/(4*D))
# A dissipative feedback rotation conditioned on each of the same outcomes
for u in [s.Rational(0),s.Rational(1,10),s.Rational(1,3)]:
    rotated=[k(((1-u**2)*eye+t*2*u*s.I*Y)/(1+u**2),eye)*K for t,K in zip([-1,1],Ks)]
    f,e,loss=read(rotated)
    assert f==F and e>=loss>=F/(4*D)
    print('feedback u energy eps',u,e,loss)
# Exact nonlocal, energy-conserving partial exchange with initially unexcited pointer
# 00 -> 00, 10 -> sqrt(1-u^2)10 + u 01; measure pointer in X.
u=s.Rational(4,5)
ops=[s.Matrix([[1,t*u],[0,s.sqrt(1-u*u)]])/s.sqrt(2) for t in [-1,1]]
assert sum([o.H*o for o in ops],s.zeros(2))==eye
assert sum([o*s.diag(1,0)*o.H for o in ops],s.zeros(2))==s.diag(1,0)
assert sum(s.trace(o*X/2*o.H)**2/s.trace(o*s.diag(1,0)*o.H) for o in ops)==u*u
print('pure local vacuum exchange I, heat',u*u,0)
# Time-independent coupled apparatus. Order S1,S2,D. No switches in the Hamiltonian.
def mat(M):return np.asarray(M,dtype=complex)
def show(label,*v):print(label,*('%.10g'%i for i in v))
hs,hd,hi=map(mat,[k(H,eye),k(s.eye(4),-Z),k(k(X,eye),Y)])
M=hs+hd+hi
P0=mat(k(P,s.diag(1,0)))
dP0=mat(k(dP,s.diag(1,0)))
O=mat(k(s.eye(4),X))
xb=mat(X)/sqrt(2)
print('t, information, field, detector, interaction increments')
for t in [0,.05,.25,.5,1.,2.,4.,8.]:
    U=expm(-1j*t*M)
    B=U.reshape(4,2,4,2)[:,:,:,0]
    Ks=[(B[:,0,:]+z*B[:,1,:])/sqrt(2) for z in [-1,1]]
    assert np.linalg.norm(sum(K.conj().T@K for K in Ks)-np.eye(4))<1e-12
    R=U@P0@U.conj().T
    def tr(L):return np.trace(L).real
    I=tr(O@U@dP0@U.conj().T)**2/(1-tr(O@R)**2)
    inc=[tr((R-P0)@A) for A in (hs,hd,hi)]
    assert abs(sum(inc))<1e-12
    F=sum(tr(K@mat(dP)@K.conj().T)**2/tr(K@mat(P)@K.conj().T) for K in Ks)
    assert abs(F-I)<1e-12
    show('sensor',t,I,*inc)
# Exactly solvable finite bath counterterm. Local and normal energies positive.
freq=np.array([.6,1.,1.4,2.])
g=np.array([.1,.12,.15,.18])
V=np.diag(np.r_[1.,freq**2])
V[0,0]+=sum((g/freq)**2)
V[0,1:]=-g
V[1:,0]=-g
ev,U=np.linalg.eigh(V)
assert min(ev)>0
def values(t):
    disp=(U[0]**2)@np.cos(np.sqrt(ev)*t)
    noise=sum(g*g/(2*freq*np.tanh(freq/2))*np.cos(freq*t))
    kernel=sum((g/freq)**2*np.cos(freq*t))
    return disp,noise,kernel
for t in [0,10,100,1000,10*pi]:
    show('t response noise friction',t,*values(t))
assert np.allclose(values(0)[1:],values(10*pi)[1:])
print('finite bath recurrence at 10 pi')
