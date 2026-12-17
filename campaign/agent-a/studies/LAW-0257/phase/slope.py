import phase as p
import numpy as np
from flint import arb as A,ctx
from math import comb
a=p.initial(274)
I=np.fft.fftfreq(48)
mask=np.sign(np.where(I[:,None]==0,I[None,:],I[:,None]))
for bits in [128,192]:
 ctx.prec=bits
 Y=A('.1');base=A('.00353545','1e-7')
 # Bound gamma to cover the implemented physical decay and g=0
 ga=A('2.5e-13','2.5e-13')
 ang=A('1.7449174386081694','1.01e-10')
 C=ang.cos();S=ang.sin()
 cos=[(2*A.pi()*j/48).cos() for j in range(48)]
 sin=[(2*A.pi()*j/48).sin() for j in range(48)]
 def plane(l):
  z=np.argwhere((mask==1)&(a[l]!=0))
  modes=[(int(i),int(j),A(float(a[l,i,j].real)),A(float(a[l,i,j].imag))) for i,j in z]
  for x in range(48):
   for y in range(48):
    T=U=A(0)
    for i,j,b,c in modes:
     k=(x*i+y*j)%48
     T+=b*cos[k]-c*sin[k]
     U+=b*sin[k]+c*cos[k]
    yield 2*(T*C-U*S)
 def coeff(u,n):
  return [u*comb(n,i)*Y**(n-i) for i in range(n+1)]
 f=coeff(48,7)
 for j,r in enumerate(coeff(-48,3)):f[j]+=r
 g=coeff(A(80,16)*ga,6)
 # odd terms of total degree >=3, with the linear mean identically zero
 D=A(0)
 for q,v in zip(plane(0),plane(1)):
  power=[q**i for i in range(8)]
  S0=sum(f[j]*power[j]*(base if j%2 else v) for j in range(2,8))
  S1=sum(g[j]*power[j]*((v*v+(base*base if j>=3 else 0)) if j%2 else 2*base*v) for j in range(1,7))
  D+=2*(S0+S1)
 d=D/(48*48)
 assert d>A("3.58e-22") and d<A("3.62e-22")
 print(bits,d.str(12))
