"""Chain and block comparisons with a matched reweighting estimator."""
import numpy as np,sys
data=np.loadtxt(sys.argv[1]).reshape(3,4,1600,9)
def read(batch):
    n,t,p,h=batch[...,3:7].T
    vol=.9**4*256+n*(1.1**4-.9**4)
    x=np.array([vol,t,p,h])
    def avg(y):
        w=np.exp(y-y.max());w/=w.sum()
        return x@w,1/(w@w*len(w))
    base=x.mean(1)
    neg,a=avg(.045*vol);pos,b=avg(-.045*vol);loc,c=avg(-.2*t)
    return np.r_[base,vol.var(),pos-neg,loc-base,(pos[0]-neg[0])/.09+vol.var(),min(a,b,c)]
def stats(b):
    x=np.array([read(z) for z in b]);return x.mean(0),x.std(0,ddof=1)/np.sqrt(len(b))
out=[]
chains=[]
for j,d in enumerate(data):
    print('mode, accepted links, site changes/attempt',j,d[...,7].mean()/1024,d[...,8].mean()/256)
    mu,se=stats(d)
    coarse,be=stats(d.reshape(64,100,9))
    for name,v in [('base and var',slice(5)),('d+ minus d-',slice(5,9)),('local minus base',slice(9,13)),('derivative error and ESS',slice(13,15))]:
        print(name,mu[v],'chain SE',se[v],'block SE',be[v])
    print('cold-hot and second-first baseline',stats(d[::2])[0][:4]-stats(d[1::2])[0][:4],
           stats(d[:,800:])[0][:4]-stats(d[:,:800])[0][:4])
    ess=min(read(a)[-1] for a in d);print('min chain ESS fraction',ess)
    assert ess>.1
    if j==2:assert max(abs(mu[5:9]))<1e-10
    else:assert mu[5]+3*se[5]<0
    assert mu[10]+3*se[10]<0
    for k,chain in enumerate(d):
        chains.append([j,k,*read(chain)])
        for l,z in enumerate(chain.reshape(16,100,9)):
            out.append([j,k,l,*read(z)])
np.savetxt('blocks.csv',out,delimiter=',',fmt='%.10g',comments='',header='mode,chain,block,V,slice,plaq,hop,varV,dV,dslice,dplaq,dhop,locV,locSlice,locPlaq,locHop,derivError,ESSfrac')
np.savetxt('chains.csv',chains,delimiter=',',fmt='%.10g',comments='',header='mode,chain,V,slice,plaq,hop,varV,dV,dslice,dplaq,dhop,locV,locSlice,locPlaq,locHop,derivError,ESSfrac')
