from flow import bath
import numpy as np
from flint import arb as A,ctx
from hashlib import sha256
def show(*s):
 print(*[x.str(11) if isinstance(x,A) else x for x in s],flush=True)
def certify(mode,width):
 F,*_=bath(mode,width)
 B=F.x; B=B[:np.searchsorted(B,1500**4)+1];T=F(B);S=F(B,1)
 assert T[0]==0 and S[0]==0
 show('mode width cells inputsha256',mode,width,len(B)-1,sha256(np.column_stack([B,T,S]).astype('<f8').tobytes()).hexdigest())
 scale=3*(A('2.435e18')*A('5e-12'))**2;top=A(1500)**4
 assert A(B[-1].item())>top
 assert abs(A(B[0].item())-A('10.75')*A.pi()**2*A('.005')**4/30)<A('1e-22')
 accum=tv=A(0)
 left,f,g=map(A,(B[0].item(),T[0].item(),S[0].item()))
 limit=A('.30');low=A('-.002');minD=A('-.01');maxD=A('.32')
 for r,j,k in zip(B[1:].tolist(),T[1:].tolist(),S[1:].tolist()):
  right,q,s=A(r),A(j),A(k);h=right-left
  assert h>0
  controls=[f,f+h*g/3,q-h*s/3,q]
  der=[g,3*(q-f)/h-(g+s),s]
  assert min(controls)>low*left and max(controls)<limit*left
  assert min(der)>minD and max(der)<maxD
  # Spline controls may have equal magnitudes within rounding.
  # Arb.max encloses the maximum instead of comparing midpoints.
  Fmax=abs(controls[0])
  for t in controls[1:]:Fmax=Fmax.max(abs(t))
  Dmax=abs(g).max(abs(s)).max(abs(der[1]))
  tv+=Dmax*h*(top/left).sqrt()/scale
  accum+=Fmax*h/(left*left)
  left,f,g=right,q,s
 show('weighted variation integralAbsTrace',tv,accum)
 assert tv<A('.0001') and accum<3
for ctx.prec in (128,192):
 show('precision',ctx.prec)
 for sign,width in [(0,.12),(-1,.12),(1,.12),(0,.24)]:certify(sign,width)
