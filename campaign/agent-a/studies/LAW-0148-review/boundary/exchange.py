"""Transport on actual Laurent representatives, including both grading signs."""
from variation import Base, combine, closed, mul
from ambient import sign,char
import sympy as s
base=Base('0111')
M=base.M
A=base.A
P=[1,0,6,7,8,9,2,3,4,5,11,10,12]
def swap(v):
    return {(P[i],P[j],(k&4)+2*(k&1)+(k&2)//2,x[4:]+x[:4],b,a):
            sign((a.bit_count()-1)*(b.bit_count()-1)+int((k&3)==3))*c
            for (i,j,k,x,a,b),c in v.items()}
T=s.zeros(26)
from ambient import compute
basis,dec=compute(M,True)
B=[k for k in basis[1] if not char(k)]
for i,aa in enumerate(A):
    v=swap(aa)
    assert swap(v)==aa
    closed(M,v)
    r,d=dec[1].reduce(M.retract(v),{})
    assert not r and set(d)<=set(B)
    for u,c in d.items():T[B.index(u),i]=c
assert T*T==s.eye(26)
X=s.symbols('x0:26')
Y=T*s.Matrix(X)
print('exchange',list(Y))
assert [Y[k] for k in (16,23,17,22,24,25)]==[X[k] for k in (23,16,22,17,25,24)]
p=s.zeros(26,1)
for line in open('cubic0111.csv'):
 i,j,k,l,c=map(s.Rational,line.split())
 p[i]+=c*X[j]*X[k]*X[l]
assert not any((T.T*p.xreplace(dict(zip(X,Y)))-p).applyfunc(s.expand))
for i in [0,6,8,10,9,11,12,14,16,18,20,21,24]:
 for j in [0,6,8,10,9,11,12,14,16,18,20,21,24]:
    assert swap(mul(A[i],A[j]))==mul(swap(A[i]),swap(A[j]))
print('169 ordered product checks and all cubic rows passed')
