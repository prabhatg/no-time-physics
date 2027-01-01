"""Recreate reduced.json. Supply downloaded Pantheon+SH0ES.dat and Pantheon+SH0ES_STAT+SYS.cov.
The --selected option accepts just the selected covariance as a NumPy array in release order."""
import sys,hashlib,json
import numpy as np
from scipy.linalg import cholesky,solve_triangular
from scipy.special import roots_legendre
from pathlib import Path
def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()
def products(data,M):
    lines=Path(data).read_text().splitlines()
    cols=lines[0].split()
    rows=np.array([s.split() for s in lines[1:] if s.strip()])
    def get(n,dtype=float):return rows[:,cols.index(n)].astype(dtype)
    z=get('zHD')
    mask=(z>=.023)&(z<=.45)&(get('IS_CALIBRATOR')==0)
    assert np.array_equal(np.flatnonzero(mask),np.arange(330,1455))
    z=z[mask]
    h,y,c,x,s=[get(n)[mask] for n in ['zHEL','m_b_corr','c','x1','IDSURVEY']]
    cid=get('CID',str)[mask]
    if M.shape==(1701,1701):M=M[np.ix_(mask,mask)]
    assert M.shape==(len(z),len(z)) and np.max(abs(M-M.T))<1e-12
    out={'n':len(z),'objects':len(set(cid)),'cov_sha256':digest(M),
         'rows_sha256':digest(np.array([z,h,y,c,x,s])),'contrasts':{},'windows':{}}
    def mag(om,n=32):
        t,w=roots_legendre(n)
        r=(z/2)*(((1+om*((1+z[:,None]*(1+t)/2)**3-1))**(-.5))@w)
        return 5*np.log10((1+h)*r)
    om=.2975
    assert np.max(abs(mag(om,64)-mag(om)))<2.e-13
    dx=(mag(om+.00001)-mag(om-.00001))*(.0086/.00002)
    C=M+np.outer(dx,dx)
    R=y-mag(om)-24
    T=-2.5*np.log10(1+z)
    D=np.ones_like(z)
    def calc(lab,keep,base,obs=R,cov=C):
        A=np.column_stack([obs,T]+base)[keep,:]
        V=cov[np.ix_(keep,keep)]
        L=cholesky(V,lower=True)
        W=solve_triangular(L,A,lower=True)
        # Orthogonal removal of all common nuisance columns
        Q=np.linalg.qr(W[:,2:],mode='reduced')[0]
        F=W[:,:2]-Q@(Q.T@W[:,:2])
        g=F.T@F
        # Independent quadratic-completion check
        K=W.T@W
        result=K[:2,:2]-K[:2,2:]@np.linalg.solve(K[2:,2:],K[2:,:2])
        assert np.max(abs(result-g))<1e-6
        out['contrasts'][lab]=[len(W),len(W)-len(base),*map(float,g[[0,0,1],[0,1,1]])]
    allrows=z>0
    calc('primary',allrows,[D])
    calc('fixed-geometry',allrows,[D],cov=M)
    for q in [.2717,.3233]:
        calc(str(q),allrows,[D],y-mag(q)-24,M)
    for hi in [.10,.15,.30,.35,.40]:
        calc('to-'+str(hi),z<=hi,[D])
    calc('above-.10',z>.1,[D])
    calc('color-stretch',allrows,[D,c,x])
    calc('center-color',abs(c)<.1,[D])
    calc('per-survey',allrows,[(s==j)*1. for j in sorted(set(s))])
    calc('evolution-z',allrows,[D,z])
    calc('zHD-both',allrows,[D],R+5*np.log10((1+h)/(1+z)))
    calc('no-DES',s!=10,[D])
    for name,K in [('rows',np.ones_like(z)),('objects',np.array([1/np.sum(cid==v) for v in cid]))]:
        for low in [.325,.375,.4375]:
            A=(z>=.14)&(z<=.25)
            B=(z>=low)&(z<=.45)
            w=(A*K)/sum(A*K)-(B*K)/sum(B*K)
            assert abs(sum(w))<1e-12
            out['windows'][name+'-'+str(low)]=[int(A.sum()),int(B.sum()),float(w@R),float(np.sqrt(w@C@w)),float(w@T)]
    edges=np.array([.023,.05,.075,.10,.125,.15,.175,.20,.225,.25,.275,.30,.325,.35,.375,.40,.425,.450001])
    W=np.array([((z>=a)&(z<b)).astype(float) for a,b in zip(edges,edges[1:])])
    n=W.sum(1)
    W=W/n[:,None]
    out['bins']={'count':list(map(int,n)),'z':(W@z).tolist(),'residual':(W@R).tolist(),
                 'template':(W@T).tolist(),'cov':(W@C@W.T).tolist()}
    # Exploratory multi-window bound. Split the final bin to cover z=.15 shifted by 1.25.
    edges=np.insert(edges,-1,.4375)
    W=np.array([((z>=a)&(z<b)).astype(float) for a,b in zip(edges,edges[1:])])
    W=W/W.sum(1)[:,None]
    hf=get('USED_IN_SH0ES_HF')[mask]==1
    flow=np.array([np.mean(z[(cid==m)&hf]) for m in sorted(set(cid[hf]))])
    assert min(flow)>.023 and max(flow)<.15
    out['envelope']={'edges':edges.tolist(),'residual':(W@R).tolist(),'cov':(W@C@W.T).tolist(),
                     'flow_z':sorted(flow.tolist())}
    return out
if __name__=='__main__':
    if '--selected' in sys.argv:
        M=np.load(sys.argv[2])
    else:
        arr=np.fromfile(sys.argv[2],sep=' ')
        assert arr[0]==1701
        M=arr[1:].reshape(1701,1701)
    print(json.dumps(products(sys.argv[1],M),indent=1))
