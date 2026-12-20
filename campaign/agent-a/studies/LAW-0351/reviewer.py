"""Independent LAW-0351 audit. Run in a clean folder with the pinned numpy/scipy.
Uses isotropic normals, real skew SVD, and the Hermitian pencil iD v = r Re(W) v.
One real field, report the slopes for four independent identical fields.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import svd,eigvalsh,norm
from scipy.stats import t as student
from itertools import product

def host(n,seed):
    g=np.random.default_rng(seed)
    x=g.normal(size=(n,3))
    b=g.uniform(size=n)**.25
    r=b*g.uniform(size=n)**(1/3)
    x*= (r/np.linalg.norm(x,axis=1))[:,None]
    t=(1-b)*g.choice([-1,1],size=n)
    dt=t[:,None]-t[None,:]
    c=dt>np.linalg.norm(x[:,None,:]-x[None,:,:],axis=-1)
    links=(c & ~(c@c)).astype(float)
    return links-links.T, ~(c|c.T|np.eye(n,dtype=bool)), abs(t)+r

def modes(d):
    u,s,_=svd(d,lapack_driver='gesvd')
    assert np.max(abs(s[::2][:len(s)//2]-s[1::2]))<1.e-10
    count=np.sum(s>1.e-10)
    assert count%2==0
    return u,s,count//2

def keep(spec,c):
    u,s,m=spec
    k=min(int(c*len(s)**.75),m)
    if k<m: assert s[2*k-1]-s[2*k]>1e-10
    return u[:,:2*k],s[:2*k],k

def entropy(b,d):
    # lambda = 1/2 + 1/r with iD v = r Re(W) v.
    r=eigvalsh(.5j*(d-d.T),.5*(b+b.T))
    assert np.max(abs(r+r[::-1]))<1e-8 and r.max()<2+1e-8
    occ=np.maximum(1/r[len(r)//2:]-.5,0.)
    occ=occ[occ>0]
    return ((1+occ)*np.log1p(occ)-occ*np.log(occ)).sum()

def one(n,j):
    d,space,size=host(n,351000+100*n+j)
    spec=modes(d)
    radius=np.array([.5,.6,.7])
    area=4*np.pi*radius**2*np.sqrt(n/(2*np.pi/3))
    for g in (.5,1):
        u,s,k=keep(spec,g)
        dt=u@(u.T@d@u)@u.T
        b=(u*(s/2))@u.T
        assert entropy(u.T@b@u,u.T@dt@u)<1e-8
        leak=norm(dt[space])/norm(dt)
        for l in (.5,1):
            e=[]; ranks=[]; comm=[]
            for r in radius:
                ix=size<r
                a=dt[ix][:,ix]
                v,_,m=keep(modes(a),l)
                ranks.append(m)
                z=v.T@a@v
                e.append(entropy(v.T@b[ix][:,ix]@v,z))
                comm.append(v@z@v.T)
            # Compare projected site fields at shared events, using canonical labels.
            small=size[size<.7]<.5
            defect=norm(comm[0]-comm[2][small][:,small])/norm(comm[0])
            slope=4*np.polyfit(area,e,1)[0]
            print(j,g,l,k,*ranks,*('%.6f'%v for v in [*e,slope,leak,defect]))
            yield slope,leak,defect

if __name__=='__main__':
    print('trial global local pairsGlobal pairs50 pairs60 pairs70 S50 S60 S70 eta4 leak nestedDefect')
    results=np.array([list(one(256,j)) for j in range(12)])
    print('global local mean_eta4 lower95 upper95 meanLeak meanNestedDefect')
    for col,(g,l) in enumerate(product((.5,1),repeat=2)):
        v=results[:,col,:]; avg=v.mean(axis=0)
        err=v[:,0].std(ddof=1)*student.ppf(.975,11)/np.sqrt(12)
        print(g,l,*('%.6f'%x for x in [avg[0],avg[0]-err,avg[0]+err,*avg[1:]]))
