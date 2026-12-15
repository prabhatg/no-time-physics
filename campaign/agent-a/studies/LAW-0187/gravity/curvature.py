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
    for e in (1/16,):
        factor=4/np.sqrt(6)*np.sqrt(2*np.pi/(3*n*e))
        f=F(k,e)
        g=F(np.maximum(k-1,0),e)
        value=e*len(t)-e**2*f.sum()
        slope=4*(e*t.sum()-e**2*((t[a]+t[b])@f+I@(f-g)))
        uniform=4*(e*len(t)-e**2*(2*f+k*(f-g)).sum())
        rows.append(factor*np.array([value,slope,uniform]))
    data.append(rows)
from source import weights,bands
flat,b,u=np.array(data)[:,0,:].T
def report(a):return '%.7f %.7f'%(a.mean(),a.std(ddof=1)/np.sqrt(len(a)))
assert abs(b.mean()-2.462)<.00051
print('flat',report(flat),'curvature',report(b),'uniform',report(u))
print('source a delta slope SE target joint-subtracted SE')
for name,d in weights()[0].items():
    for step in [(2*np.pi/(3*n))**.25,(2*np.pi/(3*n/16))**.25]:
        delta=step**2/4*(d@bands[:,3])
        w=b+delta*u
        assert np.max(abs(w-delta*u-b))<1e-12
        print(name,'%.9f %.9f'%(step,delta),report(w),'%.7f'%(4*np.pi*(1+2*delta)),report(w-delta*u))
