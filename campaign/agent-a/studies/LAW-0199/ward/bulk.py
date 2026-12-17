"""Fourier coefficients for the two uniform bounds and finite color control."""
from flint import arb as A,ctx
from itertools import product
ctx.prec=160
def tick(x):
 n=int((x*10**10).floor().unique_fmpz())
 assert n>0
 return n
for W in [8,12,16]:
 a=2*A.pi()/W
 def b(x):return ((3*(2+a.cosh())/(2+x.cos())-2).acosh()/a)**2-1
 M=(1+3*b(A.pi())).sqrt()
 # The Fourier strip and Cauchy constants used in the note
 assert 2-A(1).cosh()>A('.45') and 3*(2+a.cosh())/A('.45')+2<25
 assert 9/(2+A(1).cosh())>1 and A(4).sinh()>25
 assert 4**2+A.pi()**2<36 and 36/a**2<240 and M<26
 assert 2*241*A(-94).exp()/(1-A(-96).exp())<A('1e-36')
 def coef(n):
  return sum(b(2*A.pi()*j/96)*(2*n*A.pi()*j/96).cos() for j in range(96))/96+A(0,'1e-36')
 c=-coef(1)
 assert c>0
 k2=coef(2)
 assert k2>0
 mag=5*c**4/(128*M**7)
 ele=c**2/(8*M**5)
 print(W,'c',tick(c),'second',tick(k2),'B',tick(mag),'E',tick(ele))
 # independently summed color control with three anticommuting shifts
 p=[b(2*A.pi()*j/8) for j in range(8)]
 f=sum((1+x+y+z).sqrt() for x,y,z in product(p,repeat=3))/8**3
 s=A(0)
 for I in product(range(4),repeat=3):
  e=1+sum((p[j]+p[j+4])/2 for j in I)
  q=sum(((p[j]-p[j+4])/2)**2 for j in I if j!=2)
  r=A(0) if I==(2,2,2) else q.sqrt()
  s+=((e+r).sqrt()+(e-r).sqrt())/2
 delta=s/4**3-f
 print(W,'color per component',tick(delta),'comparison ratio',tick(delta/(12*mag)))
