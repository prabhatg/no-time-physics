"""Checks on the two quadratures and sector controls."""
import numpy as np
from scipy.special import expit
from predict import run,ref,inputs,sample
from pathlib import Path
a=np.load('locked.npz')
base=np.loadtxt('reverse.log',usecols=list(range(1,14)),skiprows=1,max_rows=3)
rows=np.array([list(map(float,x.split())) for x in Path('score.log').read_text().splitlines()[1:] if not x.startswith('GeV')])
assert np.max(abs(base-rows))<=2e-8
print('separate integrations within 2e-8')
for j in ('c','s'):
    m=a[j][:,0]
    p=expit(-m/100)
    print(j,'GeV, coupling correlation, ideal Fermi occupation mean and 95 pct',
       '%.6f %.8f %.7f %.7f %.7f'%(np.std(m),np.corrcoef(a[j][:,5:7].T)[0,1],p.mean(),*np.quantile(p,[.025,.975])))
print('K, pole, pole under common unit transformation')
for k in [18.,19.,20.]:
    d=ref.copy()
    d[4]=k
    m=run(d)[0,0]
    print(int(k),'%.7f %.7f'%(m,m*1000/1000))
# Quantify resolution of the draw integral independent of shift quadrature.
for seed in [401,402,403,404]:
    d=inputs(seed)
    def z(m):
        e=m-172.79
        return (np.sqrt(2/np.pi)/3.22*np.exp(-.5*(e/np.where(e<0,1.70,1.52))**2)).mean()
    print('scramble and Zc/Zs %.0f %.7f'%(seed,z(sample(d)[:,0])/z(sample(d,split=True)[:,0])))
