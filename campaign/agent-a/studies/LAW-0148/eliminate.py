from data148 import *
from itertools import combinations_with_replacement
R=s.zeros(26,1)
seen=[]
for line in Path('tensors.log').read_text().splitlines():
    header,*rest=line.split()
    if header=='trace':
        n,i,num,w,t=map(int,rest)
        assert n==6 and not w and not t
        R[i]+=s.Rational(num,d*12**n)*term
    else:
        i,j,d=map(int,rest)
        seen.append((i,j))
        term=s.prod(z[k] for k in (i,j) if k>=0)
assert seen==[(-1,-1)]+[(i,-1) for i in range(13)]+list(combinations_with_replacement(range(13),2))
G=(D.T*R).applyfunc(s.expand)
print('13 equations (zero-based z coordinates)')
for i,v in enumerate(G): print(i,s.factor(v))
print('a projection',s.expand(A.dot(R)))
print('symmetric',G.jacobian(z)==G.jacobian(z).T)
t=s.Symbol('t')
E=s.expand(s.integrate(z.dot(G.subs({k:k*t for k in z})),(t,0,1)))
print('E',E)
assert all(E.diff(k)==v for k,v in zip(z,G))
W=[4,6,6,4,4,8,4,4,4,3,6,6,4]
assert s.expand(12*E-sum(i*u*v for i,u,v in zip(W,z,G)))==162*z[9]
print('12E - weighted derivative =',162*z[9])
