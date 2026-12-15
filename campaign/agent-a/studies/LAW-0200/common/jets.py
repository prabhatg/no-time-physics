from flint import arb as A,ctx
import sys
sys.path.insert(0,'../bulk')
from mesh import stencil,emit
ctx.prec=160
for W in [8,16,32,64,128,256]:
 L=4*W
 for b in range(7):
  print(W,b)
  a=2*A.pi()/W
  emit(10**8/(8*A.pi())**3)
  for i in range(L//2+1):
   if b<3:f,d=stencil(W,L,i,b)[:2]
   else:
    c=list(map(A,(open('coefficients').read() if b==3 else open('extended').readlines()[b-4]).split()))
    c=[2-sum(v*k*k for k,v in enumerate(c,2))]+c
    t=2*A.pi()*i/L
    f=sum(v*(1-(j*t).cos()) for j,v in enumerate(c,1))/a**2
    d=sum(j*v*(j*t).sin() for j,v in enumerate(c,1))/a
    assert i==0 or f>0
   emit(f/100);emit(d)
