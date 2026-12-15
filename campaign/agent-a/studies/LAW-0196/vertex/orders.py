"""Exact ordered response on a reduced face ring, dividing out the common i²."""
from flint import fmpq_mat as matrix, fmpq
def tab(f):return matrix([[f(i,j) for j in range(4)] for i in range(4)])
def comm(X,Y):return X*Y-Y*X
I=tab(lambda i,j:int(i==j))
K=tab(lambda i,j:-fmpq(int((i+1)%4==j),4))
H=fmpq(3,2)*I+K+K.transpose()
G=H.inv()
J=K-K.transpose()
g=tab(lambda i,j:int(i==j==0))
Y=comm(H,g)
C=comm(J,g)
first=G*J*G*Y*G
second=G*Y*G*J*G
contact=-G*C*G
expected=comm(g,G*J*G)
assert first+second+contact==expected
def sq(M):return sum(v*v for v in M.entries())
for k,U in zip(['X,Y','Y,X','contact','expected'],[first,second,contact,expected]):
    assert sq(U)>0
    print(k,sq(U))
print('G',*G.entries())
