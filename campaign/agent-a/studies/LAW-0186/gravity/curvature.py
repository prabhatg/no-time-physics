"""Independent pair-level retention derivative, with no fitted geometric response."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.special import comb
from common import sample,intervals
def F(k,e):
    return sum(c*comb(k,j)*e**j*(1-e)**(k-j) for j,c in enumerate((1,-9,16,-8)))
n=2048
data=[]
for rep in range(24):
    p,o=sample(4,n,rep)
    t=(p[:,0]-1)**2
    a,b=np.where(o)
    R=csr_matrix(o,dtype=float)
    I=(R.multiply(t[None,:])@R).toarray()[a,b]
    k=intervals(o)[a,b]
    rows=[]
    for e in (1/16,1/4):
        factor=4/np.sqrt(6)*np.sqrt(2*np.pi/(3*n*e))
        f=F(k,e)
        g=F(np.maximum(k-1,0),e)
        value=e*len(t)-e**2*f.sum()
        slope=4*(e*t.sum()-e**2*((t[a]+t[b])@f+I@(f-g)))
        rows.append(factor*np.array([value,slope]))
    data.append(rows)
D=np.array(data)
print('retention flat SE derivative SE target')
for i,e in enumerate([1/16,1/4]):
    print(e,*('%.7f'%x for x in np.stack([D.mean(0)[i],D.std(0,ddof=1)[i]/np.sqrt(24)],1).ravel()),'%.7f'%(4*np.pi))
assert abs(D.mean(0)[0,1]-2.462)<.00051
