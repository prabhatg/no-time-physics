from model import *
import sys,host
host.rng=np.random.default_rng(319676)
rows=[];raw=[]
for n in [6,8,10,12]:
    a0=8/n
    print('regular',n,*light(np.full(n,a0),'dual'))
    for eps in (.15,-.15):print('alternating',n,eps,*light(a0*(1+eps*(-1.)**np.arange(n)),'dual'))
    maxz=0
    for b in (1,4,16):
        cell=[];counts=[]
        for k in range(12):
            stat,w,x,*_=host.sample(n,b)
            counts.append(stat[0])
            if w is None:continue
            a=w[0]*a0
            v=np.array([light(a,s) for s in ['edge','dual']])
            assert abs(v[1,-1])<1e-10
            cell.append(v);raw.append([n,b,k,stat[0],*a,*([0]*(12-n)),*v.ravel()])
        arr=np.array(cell);assert len(arr)>1
        mu=arr.mean(0);se=arr.std(0,ddof=1)/np.sqrt(len(arr))
        print('sample',n,b,len(arr),min(counts),max(counts))
        for i in range(2):
            print('result',n,b,i,*('%.9f'%z for z in [*mu[i],*se[i],np.sqrt(np.mean(arr[:,i,1]**2)),np.mean(abs(arr[:,i,2]-.003199))]))
        if b==1:ref,err=mu,se
        else:maxz=max(maxz,np.max(abs(mu-ref)/np.maximum(1e-10,np.hypot(err,se))))
    print('maxz',n,round(maxz,5))
if '--write' in sys.argv:np.savetxt('refine.dat',raw,fmt='%.12g')
assert np.allclose(raw,np.loadtxt('refine.dat'),atol=2e-9,rtol=2e-8)
