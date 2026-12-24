"""Perihelion-template GLS. No default data files or network calls.
Use python annual.py for analytic checks, or python annual.py rows.csv covariance.csv
for a data-owner fit. See annual.md for calibration and validity requirements.
"""
import sys
import csv
import numpy as np
from scipy.stats import norm
from scipy.linalg import solve_triangular

def fit(t,c,s,y,C,nuisance=None):
    """Return fitted solar coefficient, its known-covariance SE, and residual df."""
    v=np.column_stack([t,c,s,y])
    n=len(v)
    X=np.column_stack([c,np.ones(n),t-np.mean(t),s])
    if nuisance is not None:X=np.column_stack([X,nuisance])
    if C.shape!=(n,n) or not np.all(np.isfinite(C)) or not np.allclose(C,C.T,atol=1e-12,rtol=1e-10):
        raise ValueError("invalid covariance")
    if not np.all(np.isfinite(X)) or not np.all(np.isfinite(y)) or n<=X.shape[1]:
        raise ValueError("invalid rows or insufficient residual degrees of freedom")
    L=np.linalg.cholesky(C)
    A=solve_triangular(L,X,lower=True)
    z=solve_triangular(L,y,lower=True)
    scale=np.linalg.norm(A,axis=0)
    if min(scale)<=0 or np.linalg.cond(A/scale)>1e9:
        raise ValueError("template confounded with nuisance or design ill-conditioned")
    Q,R=np.linalg.qr(A/scale,mode="reduced")
    coeff=np.linalg.solve(R,Q.T@z)/scale
    w=np.linalg.solve(R.T,np.eye(R.shape[0])[0])/scale[0]
    return float(coeff[0]),float(np.linalg.norm(w)),n-X.shape[1]

def analyze(rows,cov):
    with open(rows,newline='') as f:
        reader=csv.DictReader(f)
        base=['id','time_year','cos_avg','sin_avg','d_eff']
        fields=reader.fieldnames or []
        if fields[:5]!=base or len(set(fields))!=len(fields) or any(not c.startswith("nuis_") for c in fields[5:]):
            raise ValueError("requires id,time_year,cos_avg,sin_avg,d_eff and optional nuis_*")
        data=list(reader)
    ids=[r['id'] for r in data]
    if not all(ids) or len(ids)!=len(set(ids)):raise ValueError("nonunique or empty IDs")
    v=np.array([[float(r[k]) for k in fields[1:]] for r in data])
    with open(cov,newline='') as f:
        M=list(csv.reader(f))
    if M[0]!=['id']+ids or [r[0] for r in M[1:]]!=ids:raise ValueError("covariance IDs must match order")
    C=np.array([r[1:] for r in M[1:]],float)
    r=fit(*v[:,:4].T,C,v[:,4:])
    print('conditional GLS coefficient %.9g SE %.9g residual df %d'%r)
    print("Check blinding, seasonal controls, bias, losses and transfer before interpreting the interval.")
    if r[1]>.65:print("Does not meet LAW-0455 precision target.")
    else:print('If every gate passes, fixed decision half-width %.9g'%(0.25+.65*norm.isf(.005)))

def check():
    n=36
    t=(np.arange(n)+.5)/12
    c=np.sinc(1/12)*np.cos(2*np.pi*t)
    s=np.sinc(1/12)*np.sin(2*np.pi*t)
    C=np.eye(n)*2.7**2
    y=5+3*t-4*s-3.96*c
    A,se,df=fit(t,c,s,y,C)
    assert abs(A+3.96)<1e-10 and se<.65
    print("Analytic design and synthetic checks only. Units 1e-26 e cm.")
    print('36-window injected coefficient %.6f SE %.6f residual df %d'%(A,se,df))
    T=.25+.65*norm.isf(.005)
    alpha=norm.sf((T-.25)/.65)+norm.cdf((-T-.25)/.65)
    print('threshold %.6f worst size %.9f'%(T,alpha))
    for name,d in [('one',3.96),('six',23.76),('half_transfer',1.98),('Blum_extrapolation',8.25)]:
        x=d-.25
        power=norm.sf((T-x)/.65)+norm.cdf((-T-x)/.65)
        print('%s: nominal amplitude %.6g net power lower bound %.7f'%(name,d,max(0,power-.002)))
    for name,I,rho in [('all months AR1',np.arange(n),.4),('remove first quarter yearly',np.flatnonzero((np.arange(n)%12)>=3),0)]:
        R=rho**np.abs(I[:,None]-I[None,:])
        a,b,_=fit(t[I],c[I],s[I],y[I],2.7**2*R)
        assert abs(a+3.96)<1e-10 and b>.65
        print('%s SE %.6f, misses target'%(name,b))
    try:fit(t,c,s,y,C,c)
    except ValueError:print('Collinear annual nuisance correctly rejected.')
    else:raise AssertionError('unidentifiable waveform accepted')

if __name__=='__main__':
    if len(sys.argv)==1:check()
    elif len(sys.argv)==3:analyze(*sys.argv[1:])
    else:raise SystemExit(__doc__)
