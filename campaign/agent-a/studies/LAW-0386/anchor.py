"""Principal-sheet anchor, both punctured neighborhoods and spectral sign."""
from locus385 import R,C,pi,r0,outer,scale,lip
a,b=R(1)/50,R(3)/100
m=(pi/8).sin()
u,v=R(4)/5,R(3)/20
far=8*pi/(m**6*outer**2)*(1+u+v+6*(u/2+5*v/4)/m+42*v/(4*m*m))
assert far<1
# n+2 <= 2*2^n and n+1+14 <=15*2^n. Bound angular-log factor at r0.
# C_n<=1/2. multiplier = 1+u*(n+2)+v*(n+2)^2 plus derivative on log.
near=r0/(2*scale**2)*((1+2*u+4*v)*15+u+4*v)/(1-8*r0/scale)
slope=R(6).sqrt()/4*(1-u-v)
assert near<slope
print('outer bound %.8f, small remainder/r %.8f < %.8f'%(float(far),float(near),float(slope)))
def F(x):
 d,e,f,g=lip(x)
 return d+a*e+b*f
def check(l,h):
 x=l.union(h)
 w=F(x)
 # exclude the closed negative real ray along the upper bank
 if w.real>0 or w.imag>0 or w.imag<0:return 1
 assert h-l>R('1e-12')
 mid=(l+h)/2
 return check(l,mid)+check(mid,h)
print('closed lip covered',sum(check(R(k) if k else r0,R(k+1)) for k in range(512)))
assert F(r0).imag>0 and F(outer).real>0
for k in [1,15]:
 w=F(k)
 print('x',k,'anchor Im',w.imag.str(10),'inverse Im',(1/w).imag.str(10))
assert F(1).imag>0 and F(15).imag<0
for i in ['-.05','.14']:
 for j in ['.02','.05']:
  def boundary(k):
   d,e,f,g=lip(k)
   return (d+R(i)*e+R(j)*f).imag
  assert boundary(1)>R('.52') and boundary(15)<R('-1.20')
print('entire loop: inverse spectral sign changes')
# On 0<x<r0 upper lip, n=0 contributes (1+2a+4b)/2 in units pi*(x/scale)^2.
# n+2 <= 2*2^n and C_n <= 1/2. Sum magnitude for n>=1.
q=4*r0/scale
assert (1+2*a+4*b)*q/(1-q)<1+2*a+4*b
print('anchor negative-ray exclusion down to zero, all nonnegative additive mass shifts')
