import numpy as np
d=np.loadtxt('repeat.dat')
ref=np.loadtxt('sea.dat')
assert d.shape==(195,24)
ref=ref[ref[:,0]==3]
assert np.allclose(d[:,:6],ref[:,:6],rtol=1e-11,atol=1e-13)
mult=np.array([1,6,12,8])
def measure(m):
    w=np.exp(-2*(m[:,4]-m[:,4].min()))
    y=(w@m[:,6:])/sum(w)
    c=y[10:].reshape(4,2)
    p=c[:,1]/c[:,0]
    return np.r_[y[0],p,(mult*p)@np.arange(4)/(mult@p),np.log(p[0]/p[3])]
print('N start VarRel P10/P00 P11/P01 P12/P02 P13/P03 meanRSquared logLocalFar')
for n in (4,8,12):
    for k in (-1,0,1):
        m=d[(d[:,1]==n)&(d[:,2]==k)]
        y=measure(m)
        fmt=lambda a:' '.join('%.7g'%v if abs(v)>1.e-14 else 'tiny' for v in a)
        print(n,k,fmt(y))
        if k>=0:
            err=np.std([measure(m[np.arange(len(m))//4!=j]) for j in range(8)],axis=0)*np.sqrt(7)
            print('err',fmt(err))
        else:assert abs(y[-2]-2)<1.e-10
def sector(m):
    w=np.exp(-2*(m[:,4]-m[:,4].min()))
    a,b,c=(w@m[:,7:16]).reshape(3,3).T
    return np.r_[b/a,c/a]
print('N start VarRel(32,64,128) ProbNonzero(32,64,128)')
for n in (4,8,12):
    for k in (-1,0,1):
        m=d[(d[:,1]==n)&(d[:,2]==k)]
        y=sector(m)
        assert min(y)>=0 and min(y[:3]-y[3:])>-1e-13
        print(n,k,fmt(y))
        if k>=0:
            err=np.std([sector(m[np.arange(len(m))//4!=j]) for j in range(8)],axis=0)*np.sqrt(7)
            print('err',fmt(err))
# Combined charged-sector free-energy cost (both signs and all nonzero charges).
print('N start deltaF(nonzero vs zero) probability')
for n in (4,8,12):
    for k in (-1,0,1):
        m=d[(d[:,1]==n)&(d[:,2]==k)]
        p=sector(m)[-1]
        print(n,k,fmt([np.log((1-p)/p)/n,p]) if p>1e-14 else 'below reporting threshold')
