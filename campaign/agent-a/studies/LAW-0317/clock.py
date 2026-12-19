import numpy as np
from capacity import width
rng=np.random.default_rng(317071)
rho=32
def rank(x):
    return x[np.argsort(x[:,0]),1]
def sample(t,L,boost):
    p=rng.uniform([0,-L],[t+L,t],(rng.poisson(rho*(t+L)**2/2),2))
    a=(p[:,0]<t)&(p[:,1]>=0)
    b=(p[:,0]>=L)&(p[:,1]<t-L)
    out=[]
    for mask in [a,b,a&b]:
        x=p[mask]
        r=rank(x*[boost,1/boost])
        assert np.array_equal(r.argsort(),rank(x).argsort())
        out.append((len(r),*width(r,True)))
        if not L:break
    return np.array(out,dtype=float)
c=np.array([sample(2,0,1)[0] for _ in range(256)])
scale=c.sum(axis=0)/c[:,0].sum()
print('raw W null-cut covers per event',scale)
scale_se=(c-c[:,0,None]*scale).std(axis=0,ddof=1)/16/c[:,0].mean()
print('ratio SE',scale_se)
def printrow(label,x):
    print(label,'mean',x.mean(axis=0),'se',x.std(axis=0,ddof=1)/np.sqrt(len(x)))
for boost in (1,4,16):
    hosts=np.array([sample(3,1,boost) for _ in range(256)])
    a,b,i=hosts.transpose(1,0,2)/scale
    T=np.sqrt(2*a/rho)
    R=np.sqrt((a+b)/rho)-np.sqrt(2*i/rho)
    np.savetxt('hosts'+str(boost)+'.csv',hosts.reshape(len(hosts),-1),fmt='%d',delimiter=',') if __import__('sys').argv[1:] else None
    saved=np.loadtxt('hosts'+str(boost)+'.csv',delimiter=',')
    assert np.array_equal(saved,hosts.reshape(len(hosts),-1))
    print('boost',boost)
    printrow('T',T);printrow('L',R)
    for x in (T,R):
        print('propagated SE',np.hypot(x.std(axis=0,ddof=1)/16,x.mean(axis=0)*scale_se/(2*scale)))
    print('test counts min max',hosts[:,:,0].min(axis=0),hosts[:,:,0].max(axis=0))
    printrow('half overlap weight only',np.sqrt((a+b)/rho)-np.sqrt(i/rho))
    assert np.allclose(np.sqrt((a+b)/(rho/4))-np.sqrt(2*i/(rho/4)),2*R)
    print('pass T,L',abs(T.mean(0)-3)<=.15,abs(R.mean(0)-1)<=.05)
for n in [32,64,128,256,512]:
    vals=np.array([width(rng.permutation(n),True) for _ in range(80)])
    printrow(str(n)+' per event',vals/n)
