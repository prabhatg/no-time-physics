"""Post-score diagnosis only. Compare residuals directly, without subtracting squared norms."""
import numpy as np,json
from sector import devices,setup
fails=json.load(open('results.json'))['fail']
assert len(fails)==12 and all(v[1]=='sharp' and v[0][:3]==[1,4,-1] for v in fails)
err=[]
for z in devices():
    if z[3]<.1:continue
    w,r,s,d=setup(z,1)
    T=np.column_stack([(s[j]-s[j+2])[:4]/(2*np.sqrt(z[3])) for j in [0,1]])
    W=np.eye(4)-T@T.conj().T
    radius=np.linalg.norm(W@w[:4])*np.linalg.norm(W@d[:4])
    err.append(abs(radius-np.sqrt(z[4])*np.sin(z[5])*np.sin(z[6])))
print('Maximum amplitude-level residual error',max(err))
assert max(err)<1e-10
