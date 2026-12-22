"""Finite four-by-four identity, direct rational determinant check."""
import sympy as sp
I=sp.I
F=sp.Matrix([[2,1,0,0],[1,3,0,0],[0,0,4,0],[1,2*I,1-I,7]])
A=F*F.H
a=sp.symbols('a')
r=A[2,2]
v=((A-r*sp.eye(4))**2)[2,2]
Q=a*sp.eye(4)-A
fixed=Q[:2,:2].det()
# sum w_i (r-lambda_i)/(a-lambda_i) = 1+(r-a)e_k^* (aI-A)^-1 e_k
assert sp.expand(Q.det()+(r-a)*Q.minor_submatrix(2,2).det()+v*fixed)==0
print('full determinant',sp.expand(Q.det()),'r',r,'variance',v,'active complement',fixed)
