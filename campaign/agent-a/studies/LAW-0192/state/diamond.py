"""Exact determinant of the SJ Feynman covariance on a four-event interval."""
from sympy import Matrix,eye,diag,I,symbols,expand,groebner
from itertools import permutations
from math import prod
z,w,h,s=symbols('z w h s')
# w stands for conjugate z. h^2=1+s. 2s is the modulus of det R.
rules=groebner([z*w-1,z+w-2+4*s**2,h**2-1-s],z,w,h,s,extension=I)
def zero(A):
    for v in A if isinstance(A,Matrix) else [A]:
        assert rules.reduce(expand(v))[1]==0
R=Matrix([[1,1],[1,z]])
T=Matrix([[1,1],[1,w]])
U=R*T; V=T*R
D=diag(1,-1)
A=U+2*s*eye(2); B=V+2*s*eye(2)
zero(A*A-4*h*h*U);zero(B*B-4*h*h*V)
zero(A.det()-8*h*h*s);zero(B.det()-8*h*h*s)
# 4h F has blocks DAD,-2ihR,-2ihT,B
M=(D*A*D).row_join(-2*I*h*R).col_join((-2*I*h*T).row_join(B))
expected=(4*h)**4*s*(1+s)/2
zero(M.det(method='berkowitz')-expected)
zero(sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*
         prod(M[i,p[i]] for i in range(4)) for p in permutations(range(4)))-expected)
print('two polynomial verifications: det F = s(1+s)/2, trace |K| = 4h')
