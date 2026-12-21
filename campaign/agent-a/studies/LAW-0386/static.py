"""Interval enclosures for separated point potentials at fixed r/L=1,3,10."""
from locus385 import R,pi,lip,scale
from moments import ell,vals,J,M
a=vals[0]
ratios=[1,3,10]
def spectral(s):
 d,e,f,g=lip(s)
 return (d+e/50+3*f/100)/ell
# Bounds at 0<s<=.001 from the small circle and geometric log-coefficient tails
C=R('1.16')/(2*scale**2*ell)
q=4*R('.001')/scale
assert C/(1-q)<R('.44')
assert 1-R('.012')/ell-a/(1-R('.001')/8)>R('.92')
assert R('.44')*(1+a)/R('.92')**2<1
print('small density',C.str(10),(C/(1+a)).str(10))
# both continuum densities between 0 and 1 on the omitted interval
def piece(l,h,completed,depth=0):
 s=l.union(h)
 K=spectral(s)
 den=abs(K)**2
 if den>0:
  w=K.imag/(pi*den)
  v=R(0)
  if completed:
   drift=a.union(a/(1-s/8))
   den=abs(K-s*drift)**2
   if den>0:v=(1+a)*K.imag/(pi*den)
 if not den>0 or not h-l < l/90 or not abs(w)*(h-l)<R('.02'):
  assert depth<24
  m=(l+h)/2
  return [x+y for x,y in zip(piece(l,m,completed,depth+1),piece(m,h,completed,depth+1))]
 return [t*(h-l)*(-s.sqrt()*R(i)).exp() for t in [w,v] for i in ratios]
# tighter linear mesh where the low-mass density matters
acc=[R(0)]*6
for l,h,n in [(R('.001'),R(7),4000),(R(7),R(48),4096),(R(48),R(128),640),(R(128),R(512),384)]:
 # Select by exact mesh boundary, never by the rounded right endpoint of a cell.
 completed = (h == 7)
 for j in range(n):
  row=piece(l+(h-l)*j/n,h if j+1==n else l+(h-l)*(j+1)/n,completed)
  if completed: assert all(v>0 for v in row[3:])
  acc=[x+y for x,y in zip(acc,row)]
# For s>=512, |K|>0.33/ell by anchor.py. Plancherel as in moments.py, j=1
far=2*J.sqrt()/ell*R(512)**(-M)/R(2*M).sqrt()*(ell/R('.33'))**2
print('upper tail absolute before damping',far.str(7))
for j,t in enumerate(acc):
 x=ratios[j%3]
 b=1+t+R(0).union(R('.001'))
 if j<3:b+=R(0,(far*(-R(512).sqrt()*x).exp()).upper())
 else:b+=R(0).union(R('1.700')*(-R(7).sqrt()*x).exp())
 assert b.is_finite()
 print("endpoints %.8f %.8f"%(float(b.lower()),float(b.upper())));print('potential multiplier',('finite' if j<3 else 'completed'),x,b.str(9))
