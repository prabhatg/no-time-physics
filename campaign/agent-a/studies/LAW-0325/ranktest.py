from cutoff import *
X=np.loadtxt('cut800.dat')
b=np.log(2)/12/np.mean(X[:,2]-X[:,0])
def coords(x):
    return (x.argsort().argsort()+.5)/len(x)
def estimate(u,v):
    def f(x):return np.cos(2*pi*x[:,None]*np.arange(-4,5)).sum(1)
    return np.array([np.mean(f(u-a)*f(v-1+a)) for a in [.25,.75]])
def pulse(u,v,k):
    L=[q**b*np.exp(-4*d) for q in k for d in [-.02,0,.02]]
    return np.array(regions(u,v,L)).reshape(-1,3).mean(1)
def sample(g):
    u,v=draw(g,800,.9,3)
    u=coords(u);v=coords(v)
    return u,v,np.array([estimate(u,v),estimate(u,1-v)])
g=np.random.default_rng(325995)
bank=np.array([sample(g)[2] for i in range(32)])
P=bank.mean(0)
print('bank F and SE',fmt(*P.ravel(),*sem(bank).ravel()))
rows=[]
for j in range(16):
    u,v,a=sample(g);pair=[]
    for i,y in enumerate([v,1-v]):
        pair.append(pulse(u,y,[1,np.prod(a[i].clip(.2)),np.prod(P[i].clip(.2)),[1.225,.775][i]**2]))
    rows.append([*(pair[0]-pair[1]),*a.ravel()])
A=np.array(rows);save('rank.dat',A)
print('bare individual pooled oracle and F then SE',fmt(*A.mean(0),*sem(A)))
