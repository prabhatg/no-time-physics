import sys,json
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
d=np.load(root/'flags.npz')['dark']
p=np.load(root/'intervals.npz')
q=np.load(root/'hidden.npz')
t=q['target']
i=t[:,0]
context=q['context']
low,high=p['low'],p['high']
tol=1e-10
e=abs(context[:,0]-p['B'])
strict=(d[:,[0,2]].max(axis=1)<tol)
ordinary=(t[:,[1,3]].max(axis=1)<tol)
assert np.max(abs(d[-2,[0,2]]-d[-1,[0,2]]))<tol
assert max(abs(i[-2]-high[-2]),abs(i[-1]-low[-1]))<tol
summary=dict(bounds=int(sum((i>=low-tol)&(i<=high+tol))),
    third_error=float(max(abs(i-p['exact']))),
    strict_pass=int(strict.sum()),ordinary_pass=int(ordinary.sum()),
    strict_false=int(sum(strict&(i>tol))),ordinary_false=int(sum(ordinary&(i>tol))),
    uniform=[*d[16],i[16]],tight_pair=[*d[-2,[0,2]],*i[-2:]],
    context_zero=float(np.max(abs(context[:,1:]))),
    factored_max=float(e[::2].max()),bypass_min=float(e[1::2].min()))
print(json.dumps(summary,indent=2))
(root/'conversion.json').write_text(json.dumps(summary,indent=2)+'\n')
np.savetxt(root/'channels.csv',np.c_[d,low,high,p['exact'],t],delimiter=',',
           header='pX,pY,pZ,lower,upper,predicted,actual,ordinaryX,ordinaryY,ordinaryZ')
