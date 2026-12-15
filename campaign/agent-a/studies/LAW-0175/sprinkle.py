"""Exact binomial interior, independent Poisson exterior, marked equator."""
import numpy as np
import ctypes as ct,os
from scipy.spatial import cKDTree
edge=ct.CDLL(os.environ['EDGE175']).edges
edge.argtypes=[ct.c_void_p,ct.c_long,ct.c_long,ct.c_double]
edge.restype=ct.c_long
maxima=ct.CDLL(os.environ['EDGE175']).maxima
maxima.argtypes=edge.argtypes
maxima.restype=edge.restype
def radial(rng,t,r):
    a=rng.normal(size=(len(t),3))
    return np.column_stack([t,a*(r/np.linalg.norm(a,axis=1))[:,None]])
def trial(rng,N,u,v):
    B=2*u/15+4*v/5
    h=2.4*(2*np.pi/(3*N))**.25
    top=1+2*max(u,v,0)
    kept=0
    out=[]
    while kept<N:
        m=int((N-kept)*top/(1+B))+32
        t=rng.uniform(-1,1,m)
        w=(1-abs(t))**.25
        r=w*rng.random(m)**(1/3)
        t=np.sign(t)*(1-w)
        ok=rng.random(m)*top<1+2*u*t*t+2*v*r*r
        out.append(np.array([t[ok],r[ok]]))
        kept+=ok.sum()
    t,r=np.concatenate(out,axis=1)[:,:N]
    f=16*np.mean(abs(t)+r<.5)-1
    g=16*np.mean(abs(t+.5)+r<.5)-1
    U=2*(g-f)
    V=(-4*f/3-2*U/15)*5/4
    mask=(t<0)&(t>-h)&(r>1-2*h)
    interior=radial(rng,t[mask],r[mask])
    rest=(t<0)&(t>-h)&~mask
    lower=np.ascontiguousarray(np.vstack([interior,radial(ang,t[rest],r[rest])]))
    nm=maxima(lower.ctypes.data,len(lower),0,h)
    # outside the lower diamond, over-cover every possible future cone
    lo=1-h
    hi=1+2*h
    upper=1+2*max(u,0)*h*h+2*max(v,0)*hi*hi
    assert 1+2*min(u,0)*h*h+2*min(v,0)*hi*hi>0
    m=rng.poisson(N/(1+B)*2*h*(hi**3-lo**3)*upper)
    t=-h*rng.random(m)
    r=(lo**3+(hi**3-lo**3)*rng.random(m))**(1/3)
    ok=(r>1+t)&(rng.random(m)*upper<1+2*u*t*t+2*v*r*r)
    ext=radial(rng,t[ok],r[ok])
    X=np.vstack([interior,ext])
    X=np.ascontiguousarray(X)
    c=edge(X.ctypes.data,len(X),len(interior),h)
    if not os.getenv('SLOW175'):return c,U,V,nm
    ids=np.flatnonzero(r[ok]<1-t[ok])+len(interior)
    # query all spatial candidates in radius -t, then apply the full causal test
    nb=cKDTree(X[:,1:]).query_ball_point(X[ids,1:],-X[ids,0],return_sorted=False)
    i=np.repeat(np.arange(len(ids)),[len(s) for s in nb])
    j=np.concatenate(nb)
    dif=X[j]-X[ids[i]]
    valid=(dif[:,0]>0)&(dif[:,0]**2>np.sum(dif[:,1:]**2,axis=1))
    deg=np.bincount(i[valid],minlength=len(ids))
    hit=np.bincount(i[valid&(j<len(interior))],minlength=len(ids))
    assert c==np.count_nonzero((deg==1)&(hit==1))
    return c,U,V,nm
if __name__=='__main__':
    print('N u v mean edge, SEM, ratio to plane, ratio to flat, exact area ratio, U V and SEM')
    with open('counts.dat','w') as file:
        for j,N in enumerate([32768,262144]):
            for l,(u,v) in enumerate([(0,0),(.36,0),(-.36,0),(0,.18),(0,-.18)]):
                rng=np.random.default_rng(175000+j*5+l)
                ang=np.random.default_rng(275000+j*5+l)
                a=np.array([trial(rng,N,u,v) for _ in range(64)])
                with open('maxima.dat','w' if l==j==0 else 'a') as stream:
                    np.savetxt(stream,a[:,3],fmt='%d')
                a=a[:,:3]
                np.savetxt(file,a,fmt=f'{N} {u} {v} %d %.11g %.11g')
                m,U,V=a.mean(0)
                e,b,c=a.std(0,ddof=1)/8
                if l==0:base=m
                plane=4*np.pi*(3*N/(2*np.pi))**.5*3**.5/10
                print(N,u,v,' '.join('%.6f'%z for z in (m,e,m/plane,m/base,((1+2*v)/(1+2*u/15+4*v/5))**.5,U,b,V,c)),flush=True)
