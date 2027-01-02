"""Read pinned public data only. Use each release's full inverse covariance."""
import io, hashlib, json, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky
from scipy.optimize import minimize_scalar
from numpy.polynomial.chebyshev import chebvander

sources = {
    'Dovekie': ('des-science/DES-SN5YR/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/',
                'DES-Dovekie_HD.csv', 'STAT+SYS.npz'),
    'Unite': ('RyanCamo/Unite/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/unite_data/',
              'Unite_COSMO_HD.txt', 'Unite_COSMO_covtot_inv_000.npz')}
def process(name):
    base, hd, cov = sources[name]
    hashes = {}
    def get(file):
        raw = subprocess.check_output(['curl','--retry','3','-fsSL','https://raw.githubusercontent.com/'+base+file])
        hashes[file] = hashlib.sha256(raw).hexdigest()
        print(name,file,len(raw),hashes[file],flush=True)
        return raw
    lines = get(hd).decode().splitlines()
    keys = next(line.split() for line in lines if line.startswith('VARNAMES:'))
    idx = [keys.index(s) for s in ('zHD','zHEL','MU')]
    z, hel, mu = np.array([[float(line.split()[i]) for i in idx] for line in lines if line.startswith('SN:')]).T
    with np.load(io.BytesIO(get(cov)),allow_pickle=False) as data:
        n = int(data[data.files[0]].item())
        w = np.zeros((n,n))
        i,j = np.triu_indices(n)
        w[i,j] = w[j,i] = data[data.files[1]].ravel()
    assert n==len(z) and min(z)>0
    cholesky(w)
    print(name,n,min(z),max(z),flush=True)
    def project(a):
        b = w@a
        return b - w.sum(axis=1)[:,None]*(b.sum(axis=0)/w.sum())
    t = np.log1p(z)
    y = mu-5*np.log10(z*(1+hel))
    y -= y.mean()
    X = chebvander(2*t/t.max()-1,18)
    X[:,0] = y
    gram = X.T@project(X)
    assert np.allclose(gram.T,gram)
    # Direct raw control, no Chebyshev basis, neglect radiation in this control.
    nodes,weights = np.polynomial.legendre.leggauss(48)
    def lcdm(om):
        m = 5*np.log10((1+om*((1+z[:,None]*(nodes+1)/2)**3-1))**(-.5)@(weights/2))
        d = (y-m)[:,None]
        return (d.T@project(d)).item()
    fit = minimize_scalar(lcdm, bounds=(.1,.6),method='bounded')
    print('SN-only direct',name,fit.x,fit.fun,lcdm(.315),flush=True)
    result = dict(name=name,sha256=hashes,n=n,logmax=t.max(),direct=[fit.x,fit.fun,lcdm(.315)],
                  upper=gram[np.triu_indices(len(gram))].round(8).tolist())
    path = Path(name+'.json')
    if path.exists():
        old = json.loads(path.read_text())
        for k in ['n','name','sha256','logmax']: assert old[k]==result[k]
        for k in ['direct','upper']: np.testing.assert_allclose(old[k],result[k],rtol=1e-7,atol=2e-6)
        print(name,'verified')
    # Additional raw-array and sample-selection checks, outside the decision rule.
    from geometry import Curve,sn
    models=[Curve(k) for k in ['Lambda','record','roll']]
    _,whiten=sn(name)
    diff=np.column_stack([y-5*np.log10(p.I(z)/z) for p in models])
    for cut in (0,.01,.0233):
        keep=z>cut
        if cut and keep.all(): continue
        W=w[np.ix_(keep,keep)]
        if not keep.all():
            cross=w[np.ix_(keep,~keep)]
            W-=cross@np.linalg.solve(w[np.ix_(~keep,~keep)],cross.T)
        A=diff[keep]
        P=W@A
        scores=(P*A).sum(axis=0)-P.sum(axis=0)**2/W.sum()
        if not cut:
            target=[r@r for r in (whiten(p.I) for p in models)]
            np.testing.assert_allclose(scores,target,rtol=0,atol=1e-6)
        print('DIRECT',name,cut,keep.sum(),*scores)
if __name__=='__main__':
    for survey in sources: process(survey)
