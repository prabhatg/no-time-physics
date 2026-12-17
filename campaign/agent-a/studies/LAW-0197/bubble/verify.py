"""Independent endpoint validation in compact rapidity and on a Fourier grid."""
from flint import arb as A,acb as C,ctx
import sys
ctx.prec=144
cases=['1','1.95','1.98','1.99','1.995','1.9944','1.998','k015','k045','k135']
def inte(f):
 y=C.integral(f,0,A.pi()/2,rel_tol=A('1e-26'),abs_tol=A('1e-26'))
 assert y.imag.contains(0) and y.real.rad()<A('1e-20')
 return y.real
def back(E,p):
 def f(z,analytic):
  c=z.cos()
  r=(4+(p*c)**2).sqrt(analytic=analytic)
  return c/(2*r*(r+c*E))
 return inte(f)
def continuum(E,p,full):
 s=E*E-p*p
 assert s<4 and not s.contains(0)
 cov=(s/(4-s)).sqrt().atan()/(s*(4-s)).sqrt() if s>0 else (-s/(4-s)).sqrt().atanh()/(-s*(4-s)).sqrt()
 return cov if full else cov-back(E,p)
def original(E,p,full):
 def f(z,analytic):
  c,s=z.cos(),z.sin()
  a=(c*c+(s+c*p/2)**2).sqrt(analytic=analytic)
  b=(c*c+(s-c*p/2)**2).sqrt(analytic=analytic)
  return c/(4*a*b)*(1/(a+b-c*E)+full/(a+b+c*E))
 return inte(f)
def periodic(E,p,box,full):
 assert p in (0,2,4) and E>0 and E<5
 h=A(8)/box
 N=32768 if box==384 else 4096
 z=A(0)
 assert N*h>8
 for i in range(N+1):
  q=i*h
  a=(1+(p/2+q)**2).sqrt()
  b=(1+(p/2-q)**2).sqrt()
  u=a+b
  assert u>E
  z+=(1/(u-E)+full/(u+E))/(4*a*b*(1 if i else 2))
 return h*z+A(0,1/(2*(N*h)**2))
def val(E,p,box,full):
 if box:return periodic(E,p,box,full)
 return continuum(E,p,full)
def ticks(x,f=10**9):
 return int((f*x.lower()).floor().unique_fmpz()),int((f*x.upper()).ceil().unique_fmpz())
expected={(L,p,b,c) for L in [0,16,384] for p in [2,4] for b in (0,1)
          for c in (cases if not L else (['k045'] if L==16 else cases[-3:]))}
results={}
for line in open(sys.argv[1] if len(sys.argv)>1 else 'witness.txt'):
 L,p,b,c,n=line.split()
 L,p,b,n=map(int,(L,p,b,n))
 key=L,p,b,c
 expected.remove(key)
 E=2*(1-(A(int(c[1:]))/1000)**2).sqrt() if c[0]=='k' else A(c)
 k=(1-E*E/4).sqrt()
 T=A(4+p*p).sqrt()
 K=T-(E*E+p*p).sqrt()
 rest=val(E,0,L,b)
 r=1 if not L else (3000 if c=="k135" else 1000)
 x,y=[A(n+j)/10**9 for j in (-r,r)]
 assert 0<T-K*y<T-K*x<T
 assert val(T-K*y,p,L,b)<rest<val(T-K*x,p,L,b),key
 results[key]=x,y
 if not L:
  fixed=(E*E+p*p).sqrt()
  assert original(fixed,p,b).overlaps(continuum(fixed,p,b))
  if b:assert x<1<y and n==10**9
  else:assert x>1
 if L==16:assert y<A('.75')
 if L==384 and b and c=='k045':assert A('.99999')<x<y<1
 print(L,p,b,c,*ticks(k),n-r,n+r,*ticks(A.pi()/rest),flush=True)
assert not expected
for p in (2,4):
 slope=16*(back(A(2),0)-back(A(4+p*p).sqrt(),p))/A.pi()
 assert slope>0
 print('slope',p,*ticks(slope))
 for c0,c1 in zip(cases[-3:],cases[-2:]):
  assert results[0,p,0,c0][1]<results[0,p,0,c1][0]
assert abs(back(A(2),0)-(A.pi()/2-1)/8)<A('1e-20')
