"""Build lossless Gaussian normal equations on the specified cubic spline subspace."""
from pathlib import Path
import sys,urllib.request,hashlib,json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular
root=Path(sys.argv[1] if len(sys.argv)>1 else 'data')
root.mkdir(exist_ok=True)
sn='https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES'
bao='https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_'
def dataset(key,url,sha):
    path=root/('48'+key)
    if not path.exists():urllib.request.urlretrieve(url,path)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    return path
rows=dataset('sn',sn+'.dat','1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8')
cov=dataset('cov',sn+'_STAT%2BSYS.cov','abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc')
bm=dataset('baomean',bao+'mean.txt','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
bc=dataset('baocov',bao+'cov.txt','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
z,h,m=np.loadtxt(rows,skiprows=1,usecols=(2,6,8)).T
ok=z>.01
C=np.loadtxt(cov,skiprows=1).reshape(len(z),len(z))[ok][:,ok]
print("selected",sum(ok),"asymmetry",np.max(abs(C-C.T)))
L=np.linalg.cholesky((C+C.T)/2)
z,h,m=[a[ok] for a in [z,h,m]]
assert max(np.log1p(z))<1.25
y=m-5*np.log10(z*(1+h))
def whiten(a):
    return solve_triangular(L,a,lower=True)
unit=whiten(np.ones(len(z)))
def profile(v):
    w=whiten(v)
    return w-np.outer(unit,unit@w/(unit@unit))
data={'n':len(y)}
for n in [64,128]:
    A=CubicSpline(np.linspace(0,1.25,n+1),np.eye(n+1))(np.log1p(z))
    W=profile(np.column_stack([y,-A]))
    data[str(n)]=(W.T@W).tolist()
    E=lambda x:np.sqrt(.315*(1+x)**3+.685)
    t,w=np.polynomial.legendre.leggauss(40)
    def magnitude(x):return 5*np.log10((.5/E(x[:,None]*(t+1)/2))@w)
    direct=profile((y-magnitude(z))[:,None])
    q=np.r_[1,magnitude(np.expm1(np.linspace(0,1.25,n+1)))]
    print('SN direct vs spline',n,'%.9f'%float((direct.T@direct)[0,0]),'%.9f'%(q@(W.T@W)@q))
p,d,k=np.loadtxt(bm,dtype=str,skiprows=1).T
data.update(z=p.astype(float).tolist(),kind=k.tolist())
A=np.column_stack([d.astype(float),-np.eye(len(d))])
data['bao']=(A.T@np.linalg.solve(np.loadtxt(bc),A)).tolist()
Path('normal.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
