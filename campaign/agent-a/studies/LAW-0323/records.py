from grow import *
six=[(2,5,3,0,4,1),(2,5,4,0,1,3)]
from scipy.special import softmax
# A count clock with missed reports and a synchronized fundamental rival.
rng=np.random.default_rng(323765)
for n in (6,7):
    Y=np.loadtxt('orders%d.dat'%n)
    p=1/Y[:,n+1];p/=p.sum();h=Y[:,n+4]
    N=200000
    trials=h[rng.choice(len(h),N,p=p)].astype(int)
    seen=rng.binomial(trials,.5)
    q=p@(1-.5**h)
    print('n height any expected seen SE recovered height SE',n,fmt([p@h,q,np.mean(seen>0),np.sqrt(q*(1-q)/N),2*seen.mean(),2*seen.std(ddof=1)/np.sqrt(N)]))
    assert abs(2*seen.mean()-p@h)<5*2*seen.std(ddof=1)/np.sqrt(N)
# Null metric ds²=-2 du dv, same rank orders, same enclosing square, different interior separations
for p in six:
    x=(np.arange(6)+1)/7;y=(np.array(p)+1)/7
    C=adj(p)
    for b in [1,4,16]:
        assert np.array_equal(C,(x[:,None]*b<x*b)&(y[:,None]/b<y/b))
    for v in [y,y**2]:
        assert np.array_equal(C,(x[:,None]<x)&(v[:,None]<v))
        print('first two timelike and spacelike intervals',fmt([np.sqrt(2*(x[1]-x[0])*(v[1]-v[0])),np.sqrt(-2*(x[2]-x[1])*(v[2]-v[1]))]))
for m in (0,1,2):
    t=m*m/12
    a=matrices(adj((0,1,2)),t)[0][0,-1]
    b=matrices(adj((0,1,2,3)),t)[0][0,-1]
    assert abs(2*a-1+t)<1e-12 and abs(2*b-(1-t)**2)<1e-12
    print('m K3 K4 inferred m²',fmt([m,a,b,12*(1-2*a)]))
