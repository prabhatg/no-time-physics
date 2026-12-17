"""Same Gaussian paths as the fixed-cone arm, compensated homogeneous dust."""
import numpy as np
import hashlib,base64,zlib
from pathlib import Path
from paths import generate,D0,N,matter,fixed,amps
from score import score
print('Aindex r reservoir alive dustOnly beat under12 newWins lostWins positives Ypeak survival_integral empirical_variance sha256')
rows=[]
for j in range(4):
 for k in range(3 if j in (0,2) else 2):
  z,Y=generate(0,j,k);r=(len(z)-1)//6
  base=score(z,np.full((len(z),1),D0))[0]
  P=matter(z)[:,None]
  old=(Y+P>0).all(0)
  old[old]=score(z,Y[:,old])<=base
  U=(1+z)**-3
  weight=(U[1:]+U[:-1])/2
  # W=integral exp(-3n) dD, positive W lowers comoving dust mass.
  W=np.zeros_like(Y)
  for i,h in enumerate(weight):W[i+1]=W[i]+h*(Y[i+1]-Y[i])
  J=Y-W/U[:,None] # residual density after subtracting conserved reference matter
  var=(amps[j]/3)**2*(weight**2@np.diff(1/fixed(z)))
  for f in (.30,.25):
   dust=(W<f).all(0)
   live=dust&(J+P>0).all(0)
   c=np.full(N,np.inf);c[live]=score(z,J[:,live])
   win=c<=base
   positive=(J[:3*r+1]>0).all(0)&live
   peak=positive&(J[r]>D0)&(J[r]>J[3*r])
   flags=[live,dust,win,c<=12,win&~old,old&~win,positive,peak]
   bits=np.packbits(np.stack(flags),axis=1).tobytes()
   print(j,r,f,*map(np.count_nonzero,flags),'%.7f %.7f'%(var,W[-1].var()),hashlib.sha256(bits).hexdigest(),flush=True)
   rows.append(bits)
raw=b''.join(rows)
out=Path('exchange.b64')
if out.exists():assert zlib.decompress(base64.b64decode(out.read_bytes()))==raw
else:out.write_bytes(base64.encodebytes(zlib.compress(raw,9)))
