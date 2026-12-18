"""Additional exact certificates for Fierz signs, layer variance and BD averaging."""
from sympy import symbols,expand,factor,binomial,Rational as R,integrate,simplify,pi
import numpy as np
from itertools import product
# Enumerate each signed commutator using actual real-linear Clifford action.
# Real generators represented by signed permutations of 64 entries.
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from atomic import G
    from channels import H,n
O=np.eye(32,dtype=int); Z=0*O
I=np.block([[Z,-O],[O,Z]])
J=np.block([[Z[:16,:16],O[:16,:16]],[-O[:16,:16],Z[:16,:16]]])
R0=np.block([[J,Z],[Z,-J]])
L=[np.block([[x,Z],[Z,x]]) if j%2==0 else np.block([[Z,-x],[x,Z]]) for j,x in enumerate(G)]
tmp=np.eye(64,dtype=int)
b=[tmp]
for M in L:
    b.extend([q@M for q in b])
grades=[];arr=[]
for bits,mat in enumerate(b):
    k=bits.bit_count()
    if (k*(k-1)//2)%2:mat=I@mat
    assert (mat.T==mat).all()
    for unit in ([I] if n[k]==1 else [I,R0,I@R0]):
        x=unit@mat;assert (x.T==-x).all() and np.all(np.sum(abs(x),axis=0)==1)
        arr.append(x);grades.append(k)
# Orthogonality by sparse dot products
from scipy.sparse import csr_matrix
a=np.array(arr,dtype=np.int16);A=csr_matrix(a.reshape(len(arr),-1))
B=A@A.T
assert B.nnz==2016 and np.all(B.diagonal()==64)
for k in range(11):
    x=a[grades.index(k)]
    # left and right multiplication by a signed permutation
    rows=np.argmax(abs(x),axis=1);sig=x[np.arange(64),rows]
    p=a[:,rows,:]*sig[None,:,None]
    q=-a[:,:,rows]*sig[None,None,:]
    score=(p*q).sum((1,2))//64
    assert np.all(abs(score)==1)
    assert [sum(score[np.array(grades)==j]) for j in range(11)]==list(H.row(k))
print('2016 skew orthogonal matrices, 22176 sign checks')
t,x,y=symbols('t x y')
s=(x+t)**3
from sympy import summation
M=summation(s,(x,0,y-1))
V=integrate(M**2,(t,0,1))-integrate(M,(t,0,1))**2
assert expand(V).coeff(y,6)==R(1,12)
print('layer phase variance divided by pi^2',factor(V/36))
j=lambda k:6/((2*k+1)*(2*k+2)*(2*k+3)*(k+1))
assert simplify(j(x)*j(x+1)*(1+9*x+8*x*(x-1)+4*x*(x-1)*(x-2)/3)-3/((x+1)*(x+2)**2*(2*x+3)*(2*x+5)))==0
assert expand(1-9*x+8*x*(x+1)-4*x*(x+1)*(x+2)/3+(2*x-1)*(x-1)*(2*x-3)/3)==0
print('BD mean coefficients and Mellin cancellations passed')
