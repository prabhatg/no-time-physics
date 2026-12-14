"""Replay the witness directly in complex 3x3 matrices, without orbit elimination."""
from csv import DictReader
import sympy as s
def rows(f):
 with open(f+'.csv') as fd:return list(DictReader(fd))
x={r['component']:s.Rational(r['value']) for r in rows('witness')}
j=s.I*s.sqrt(3)
z=(j-1)/2
def C(r,k):
 return s.Rational(r[k+'a'])+z*s.Rational(r[k+'b'])
def move(d):return x.get(d+'_0',0)+j*x.get(d+'_1',0)
def generator(h):
 a=s.zeros(3)
 coeff=iter(x[h+str(k)] for k in range(9))
 for i in range(3):
  for k in range(i,3):
   a[i,k]=j*next(coeff)
   if i<k:
    a[i,k]-=3*next(coeff)
    a[k,i]=-s.conjugate(a[i,k])
 assert a+a.H==s.zeros(3)
 return a
assert not move('d1')
assert sum(move(r['motion'])*s.Rational(r['dw0']) for r in rows('threshold')).expand()==0
angles={}
for h in ['Qu','Qd','Le','LN']:
 Y=s.Matrix(3,3,[C(r,'') for r in rows('dirac') if r['tensor']==h])
 D=s.zeros(3)
 for r in rows('jets'):
  if r['block']==h:
   D+=move(r['direction'])*s.Matrix(3,3,[C(r,'dY%d%d_'%(i,k)) for i in range(3) for k in range(3)])
 D=D.expand()
 assert (D+x[h]*Y+generator(h[0])*Y+Y*generator(h[1])).expand()==s.zeros(3)
 # Cofactor expression for d arg det
 angles[h]=s.im(s.cancel((Y.adjugate()*D).trace()/Y.det())).simplify()
 print(h,'direct complex equation holds')
assert (angles['Qu']+angles['Qd']).simplify()==0
assert (8*angles['Qu']+2*angles['Qd']+6*angles['Le']).simplify()==3*s.sqrt(3)
print('dDelta=dw0=0, color=0, photon=sqrt(3)')
