from pathlib import Path
import numpy as np,sys
def fmt(z):return ' '.join('%.7g'%v for v in np.atleast_1d(z))
def jack(x,n,f):
    a=x.reshape(-1,n,x.shape[1]).mean(1)
    return np.std([f(y) for y in (len(a)*a.mean(0)-a)/(len(a)-1)],0)*np.sqrt(len(a)-1)
k=np.indices((4,)*3);d=(4*np.sin(np.pi*k/4)**2).sum(0)
d[0,0,0]=np.inf;G=np.fft.ifftn(1/d).real
delta=G[1,0,0]-np.array([G[2,0,0],G[1,1,0],G[1,1,1]])
print('kernel drops',fmt(delta))
@np.errstate(invalid="ignore")
def score(x):
    g=16*np.pi*delta/np.log(x[17]/x[18:21])
    return np.r_[g,quad/g[0],4*np.pi*x[6],quad/(4*np.pi*x[6]),x[-3],flat/x[-3],x[-1],x[-2],x[5]]
def lag(x):return fmt([np.corrcoef(y[1:],y[:-1])[0,1] for y in (x[:,3],x[:,6],x[:,17]-x[:,18],x[:,-3])])
for name in ['.0668','.08','.10652','.14','.17','.2','.215','.23']:
    m=float(name);b=np.cosh(8*np.arcsinh(m/2))
    quad=4*np.pi*(1/(b-1)+.04229090343)
    flat=4*np.sinh(8*np.arcsinh(m/2))/(m*np.sqrt(4+m*m)*(b-1))
    print(name,'quadratic fixedZ flatD',fmt([quad,quad/2.559,flat]))
    both=[]
    for h in [0,1]:
        a=np.loadtxt(Path(sys.argv[1])/('e'+str(h)+name))[256:]
        assert a.shape==(512,51)
        print('start',h,'accept moves max_w2',fmt([a[:,1].mean(),sum(a[:,2]),max(a[:,7])]),'lag',lag(a),'force twist D',fmt(score(a.mean(0))[[0,4,6]]))
        both.extend(a)
    z=np.array(both)
    print('est',fmt(score(z.mean(0))))
    for n in [32,64]:print('err',n,fmt(jack(z,n,score)))
if len(sys.argv)==2:quit()
print('pure m [h err32 moves anyFlux coherentFlux] cold hot')
for t in [0,1]:
    print('swap',t)
    both=[np.loadtxt(Path(sys.argv[2])/f't{t}{h}') for h in range(2)]
    for m in np.unique(both[0][:,1]):
        r=[]
        for a in both:
            x=a[a[:,1]==m]
            r.extend([x[:,4].mean(),np.std(x[:,4].reshape(-1,32).mean(1),ddof=1)/5,x[-1,3]-x[0,3],sum(x[:,5]>0),sum((x[:,5]>0)&(x[:,6]==0))])
        print(m,fmt(r))
