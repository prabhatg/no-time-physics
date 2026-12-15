"""Signed continuum soft coefficient by direct and reciprocal lattice sums."""
from flint import arb as A,ctx
import itertools
ctx.prec=160
pi=A.pi()
p=pi/4
v=(2+(3*(p.cosh()+2)/(2+p.cos())-2))*p.sin()/((2+p.cos())*(3*(p.cosh()+2)/(2+p.cos())-2).acosh().sinh())
def coeff(a,N=5):
 assert a>A('0.355') and a<A('1.01')
 s=1+2/a.sqrt()
 for x,y,z in itertools.product(range(-N,N+1),repeat=3):
  if not (x or y or z):continue
  h=x*x+y*y+a*z*z
  k=x*x+y*y+z*z/a
  s-=(-pi*h).exp()/(pi*h)+(pi*k).sqrt().erfc()/(a*k).sqrt()
 # d >= .355 m², d*>=.99 m². Each term of both sums together
 # is below 2 exp(-m²). Shell multiplicity 24 m² + 2.
 m=N+1
 assert m>=3 and 4*(-2*A(m)-1).exp()<A('.5')
 tail=104*m*m*(-A(m*m)).exp()
 return (s+A(0,tail))/(4*pi)
a=1-v*v
C=coeff(A(1))
D=coeff(a)
F=C-a*D
assert 0<F<C
def ticks(x):
 return tuple(int(y.floor().unique_fmpz())*k for y,k in ((x.lower()*10**9,1),(-x.upper()*10**9,-1)))
for name,r in [('v',v),('C1',C),('Ca',D),('signed',F),('relative',F/C)]:print(name,*ticks(r))
sh={l:d for l,r,d in (map(int,line.split()) for line in open('../green/shifts.txt')) if r==0}
it=iter([list(map(int,s.split())) for s in open('verified.txt')])
for L in (384,512,768):
 assert next(it)[:3]==[L,L,0]
 aa,bb=next(it),next(it)
 G=A(aa[3]-aa[4])/10**8+A(sh[L]+1)/10**9
 q=A(bb[2]-bb[5])/10**8+A(sh[L]-1)/10**9-A(bb[7])/(2*10**12)
 loss=F/(8*p*L)
 target=A(8).sqrt()-((2-G)**2+4).sqrt()
 lower=(q-loss)/target
 missing=q-loss-target*101/100
 assert (q-C*16/(25*8*p*L))>target*101/100
 assert lower>A('1.01')
 print(L,'loss',*ticks(loss),'score floor',ticks(lower)[0],'extra required',ticks(missing)[0])
# Cover every squared velocity up through .64 in 64 overlapping cells.
for j in range(36,100):
 a=A(2*j+1)/200+A(0,'0.0050001')
 d=coeff(a,4)
 assert C-a*d<C*16/25, (a,C-a*d)
print('signed loss upper bound 0.64 C1 for all |v| <= 0.8')
