"""Direct scalar iterations and independent finite-range lower bounds."""
import numpy as np
def jump(x,kind):
    if kind=='clip': return -np.clip(x,-1,1)/2
    if kind=='smooth':return -np.tanh(x)/2
    if kind=='offset':return np.full_like(x,.375)
    raise ValueError
def spread(n,L,kind):
    x=np.linspace(-L,L,2049)
    z=x.copy()
    for j in range(n):z+=jump(z,kind)
    d=z-x
    assert np.diff(d).max()<1e-11
    return np.ptp(d)
def lower(n,R,kind):
    # four offsets at +/-1 and +/-(1+R)
    b,a=abs(jump(1.,kind)),abs(jump(1.+R,kind))
    return 2*n*b-(n-1)*(n*a*b-b*b)/R
for kind in ['offset','clip','smooth']:
    print(kind,'laps fixed expanding bound spread_per_lap')
    for n in [1,2,8,32,128]:
        X=2*n+2
        short,long=spread(n,2,kind),spread(n,X,kind)
        bound=lower(n,X-1,kind) if kind!='offset' else 0.
        print(n,'%.9f %.9f %.9f %.9f'%(short,long,bound,long/n))
        if kind=='clip':
            assert abs(long-n)<1e-9
        elif kind=='offset':assert long==0.
        else:assert long<=n+1e-10
        assert long>=bound-1e-10
# Independent vector stress. Gradient of a convex 1-smooth radial potential, plus offset.
rng=np.random.default_rng(434)
worst=1e100
for _ in range(500):
    dim=int(rng.integers(1,9));n=int(rng.integers(1,33))
    bias=rng.normal(size=dim)*.25
    def d(x):return bias-.85*x/np.sqrt(1+x@x)
    z=rng.normal(size=dim);y=rng.normal(size=dim)
    u=d(y)-d(z);delta=np.linalg.norm(u)
    if delta==0:raise ArithmeticError
    u/=delta
    R=4.*n
    def test(q,v):
        x=q+R*v;w=x.copy();a=np.linalg.norm(d(x));b=np.linalg.norm(d(q))
        for j in range(n):w+=d(w)
        cost=(n-1)*(n*a*b-b*b)/(2*R)
        return (w-x)@v,cost
    p,c=test(z,u);m,e=test(y,-u)
    worst=min(worst,-p-m-n*delta+c+e)
assert worst>=-1e-9
print('500 vector tests minimum slack %.10f'%worst)
print('reflection at unit interval',*[2*abs((-1)**j-1) for j in range(1,7)])
