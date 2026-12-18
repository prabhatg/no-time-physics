"""Symplectic Clifford channel reduction in the 64-Majorana algebra."""
from math import comb
from sympy import Matrix,eye,Rational as F,ones,zeros, linsolve
R=range(11)
n=[3 if k%4 in (0,3) else 1 for k in R]
def chi(i,j):
    factor=-1 if n[i]==n[j]==3 else n[j]
    return factor*sum((-1)**(i*j-l)*comb(i,l)*comb(10-i,j-l) for l in range(min(i,j)+1))
m=Matrix([n[i]*comb(10,i) for i in R])
H=Matrix(11,11,chi)
print(n,m.T,sum(m))
assert H.eigenvals()=={-64:4,32:7}
E=eye(11)
Q=H+64*E
print('rank',Q.rank())
c=ones(11,1)/4
Z=Matrix.vstack(Q,E[0,:],E[1,:],E[2,:])
z=Matrix.vstack(Q*c,Matrix([0,F(17,10),0]))
assert Z.rank()==10
Z=Z.col_join(E[10,:]);z=z.col_join(Matrix([F(16,23)]))
C=Z.gauss_jordan_solve(z)[0];print(C.T)
def levels(k):
    if k==1:return [9]
    r=min(k,10-k)
    return [24+r*(10-r)-sum(10-2*i for i in range(1,j+1)) for j in [r-1,r] if 0<=j<=4]
W=zeros(11,1)
for k in R:
    if C[k]==0:continue
    count=10-k if k%2 else k
    M=count*(C[1]-C[k+(1 if k%2 else -1)])
    A=levels(k)
    print(k,C[k],A,M/C[k])
    assert min(A)*C[k]<=M<=max(A)*C[k]
    W[k]=((A[0]+A[-1])*C[k]-M)/(A[0]*A[-1])
print('response',W.T)
from sympy import symbols,simplify
x=symbols('s j r u')
y=Z.gauss_jordan_solve((Q*c).col_join(Matrix(x)))[0]
for w in (W,C):
    print('effective',simplify(sum(m[i]*w[i]*y[i] for i in R)))
assert Q.rank()==7 and Z.rank()==11 and sum(m)==2016
assert (C.T*m)[0]==504
assert 24*C[10]==10*(C[1]-C[9])
expr=simplify(sum(m[i]*W[i]*y[i] for i in R))
s,j,r,u=x
assert expr.coeff(s)<0 and expr.coeff(j)>0 and expr.coeff(r)<0 and expr.coeff(u)>0
top=lambda D,C10=0,spin=0,U=0: expr.subs({s:spin/24 if spin else 0,j:(136-F(D))/80,r:F(C10)/360,u:U})
first=top(0);second=top(9,9);rest=top(F(29,2),U=8)
assert first>top(9,9,U=8) and second>rest
for k in [first,second,rest]:
    print('one-contact W',k,float(k))
# A flattened cell has the same atom, all excitations at cost one.
flat=simplify(sum(m[i]*C[i]*y[i] for i in R))
assert flat==120+F(768,23)*j-F(216,23)*r
print('flat gap coefficient',4*(F(768,23)*9/80+F(216,23)*9/360))
a=expr.coeff(j);b=-expr.coeff(r);cc=expr.coeff(u)
gap=first-second
L=F(29,2)*a/80
m0=C[10];m1=m0-10*(m0-C[9])/(8*17)
assert m1==F(119,184)
e0=cc**2*m0*(8-m0)/(gap-8*cc)
e1=cc**2*m1*(8-m1)/(L-gap-8*cc)
assert e0>0 and e1>0
for v in [1,2]:
    coeff=4/(v*F(29,2)**2)
    low=coeff*(gap+cc*(m0-m1)-e1)
    high=coeff*(gap+cc*(m0-m1)+e0)
    print('Temple',v,'units 1e-15',int((low*10**15).floor()),int((high*10**15).ceiling()))
