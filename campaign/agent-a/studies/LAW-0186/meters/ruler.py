"""Reproduce LAW-0185 marked pairs and score frozen count-only readers."""
from common import sample
import numpy as np
import sys
from pathlib import Path

def generate(rep):
    points,R=sample(4,2048,rep)
    rng=np.random.default_rng([4,2048,rep,185603])
    lab=rng.permutation(len(R))
    rows=[]
    while len(rows)<64:
        i,j=lab[rng.choice(len(R),2,replace=False)]
        if R[i,j] or R[j,i]:continue
        d=points[i]-points[j]
        label=np.sqrt(d[1:]@d[1:]-d[0]**2)/2
        rec=[]
        for a,b in [(R[:,i],R[:,j]),(R[i],R[j])]:
            c=(a&b).sum()
            rec.append([c,a.sum()-c,b.sum()-c,len(R)-2-(a|b).sum()])
        rows.append([i,j,label,*np.ravel(rec)])
    return np.array(rows)

def length(p):
    c,x,y,_=p.T
    a=np.sqrt(c+x);b=np.sqrt(c+y)
    lo=np.zeros_like(c);hi=np.minimum(a,b)
    for _ in range(52):
        z=(lo+hi)/2
        q=z*z*(z*z-2*z*(a+b)+3*a*b)/(a*b-z*z)
        lo,hi=np.where(q<c,z,lo),np.where(q<c,hi,z)
    return np.sqrt((a-z)*(b-z)/z)

def read(cells):
    n=cells.sum(2)
    valid=(cells[:,:,:3]>0).all(2)
    raw=np.full(n.shape,np.nan)
    raw[valid]=length(cells[valid]/n[valid,None])
    ret=valid.sum(1)
    old=np.nansum(raw,axis=1)/np.maximum(1,ret)
    old[ret==0]=np.nan
    p=(cells+.5)/(n[:,:,None]+2)
    p=p.reshape(-1,4)
    l=length(p)
    h=1e-7
    g=np.array([(length(p+h*e)-length(p-h*e))/(2*h) for e in np.eye(4)]).T
    var=(p*g*g).sum(1)-(p*g).sum(1)**2
    assert min(var)>0
    w=1/var.reshape(-1,2)
    blended=np.clip(np.sum(w*l.reshape(-1,2),axis=1)/w.sum(1),0,1)
    # If X preceded Y there could be no P_X-only or F_Y-only mark.
    witness=(cells[:,0,1]+cells[:,1,2]>0)&(cells[:,0,2]+cells[:,1,1]>0)
    gated=np.where(witness,blended,np.nan)
    return np.array([old,blended,gated]).T

def fmt(a):return ' '.join('%.8g'%v for v in a)
def stats(x,p):
    valid=np.isfinite(p)
    d=(p-x)[valid];r=d/x[valid]
    return fmt([len(r),valid.mean(),x[valid].mean(),np.median(abs(r)),np.sqrt(np.mean(r*r)),max(abs(r)),np.sqrt(np.mean(d*d))])
def run(path):
    A=np.vstack([generate(rep) for rep in range(48)])
    cells=A[:,3:].reshape(-1,2,4)
    p=read(cells)
    assert np.allclose(read(cells[:,::-1]),p,rtol=1e-10,atol=1e-10,equal_nan=True)
    np.savetxt(path,np.column_stack((A,p)),fmt='%.10g')
    print('returns fraction meanTrue medianAbsRelative rmsRelative maxAbsRelative rmsAbsolute')
    for part in [slice(None,1536),slice(1536,None)]:
        x=A[part,2]
        for j,name in enumerate(('old','smooth','veto')):
            print(name,stats(x,p[part,j]))
        C=cells[part,:,0].max(1)
        for name,b in [('no overlap',C==0),('1..4', (C>=1)&(C<=4)),('5+',C>=5),('near',x<.1),('far',x>=.1)]:
            if not sum(b):continue
            print('veto',name,len(x[b]),stats(x[b],p[part,2][b]) if np.any(np.isfinite(p[part,2][b])) else 'no returns')
if __name__=='__main__':run(Path(sys.argv[1]))
