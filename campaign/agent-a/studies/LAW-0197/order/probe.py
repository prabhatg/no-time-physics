import numpy as np
from model import cases,retarded
for d,n,name,row in cases():
 B,G,K,W,C,T,J,F,k,R=retarded(d,n,row)
 overlap=lambda X:abs((X.real*X.imag).sum(axis=0))
 i=np.argwhere(~R.any(1)).flatten()
 a,b=overlap(C),overlap(F)
 j=i[np.argmax(np.minimum(a,b)[i])]
 print(d,n,name,j,'%.2e %.2e %.2e %.2e'%(a[j],b[j],max(a),max(b)),flush=True)
