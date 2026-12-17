"""Joint audited and residual histograms under independent channels."""
import numpy as np
rng=np.random.default_rng(253043)
N=16_000_000
print('speed switch port route audited click wrong other click wrong')
for s in (1,2,3):
 for q in (0,7,15):
  audit=rng.multinomial(N,np.full(16,1/16))
  for j,n in enumerate(audit):
   i=(j+q)%16
   p=.945-.0005*i-.002*(s-1)
   v=np.exp(-(.003+.0004*i+s*(.004+.003*i)+.009+.0005*j+.002*(s-2)**2+.0002*j*s+.003*(q/15)*s*s))
   row=[s,q,j,i]
   for size in (n,N-n):
    c=rng.binomial(size,p)
    w=rng.binomial(c,(1-v)/2)
    row.extend((size,c,w))
   print(*row)
