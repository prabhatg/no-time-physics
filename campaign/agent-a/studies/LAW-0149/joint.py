# Derivatives for tangential order three and normal order four.
# fast.py reuses S at one earlier order for each tangent.
from projection import *
from eliminate import E
S=s.zeros(26,9)
j=-1
for line in open('response.log'):
 h,*fields=line.split()
 if h=='op':
  j+=1
  d=int(fields[1])
 else:
  n,i,q,e,f=map(int,fields)
  assert h=='trace' and n==6 and not e and not f
  S[i,j]=s.Rational(q,d*12**6)
assert j==8
pr('response',D.T*S)
P=s.expand(E+b.dot(S*w)+w.dot(C.T*L*C*w)/2)
print('potential',P)
vs=list(z)+list(w)
G=s.Matrix([P.diff(v) for v in vs])
for v,r in zip(vs,G):
 if r:print(v,s.factor(r))
print('ideal',s.groebner([r for r in G if r],*vs))
