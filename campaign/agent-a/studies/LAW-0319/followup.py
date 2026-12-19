from fractions import Fraction as F
import numpy as np
import sys
from host import cycle
for n in (4,8,12):
    s=[(-1)**i for i in range(n)]
    for delta in (F(0),F(1,4)):
        a=[1+h*delta for h in s]
        def change(k,kind):
            # First minus second energies, reflected and unreflected.
            out=0
            for i,(w,h) in enumerate(zip(a,s)):
                X=-k+F(h,2)
                off=F(h,4) if kind=='center' else 0
                out+=w*((X-off)**2-(k-off)**2)/2
                if kind=='outgoing':out-=w/8
                if kind=='other':out+=F(i*i*h,7)
            return out
        shifts=[]
        for kind in ('outgoing','other','center'):
            v=[change(k,kind) for k in (0,1)]
            assert v[1]-v[0]==(0 if kind=='center' else -n*delta/2)
            shifts.append(tuple(str(x) for x in v))
        print('n delta outgoing other centered',n,delta,*shifts)
rng=np.random.default_rng(319697)
def measure(n,T,M):
    x=np.arange(n)+rng.uniform(-.15,.15,n)
    y=rng.uniform(0,n,M);t=rng.uniform(0,T,M)
    ticks=rng.poisson(256*T)
    def sep(a,b):return abs((a[:,None]-b+n/2)%n-n/2)
    past=(sep(y,y)<t[:,None]-t).sum(1)
    S=sep(y,x)<t[:,None]
    pairs=S[(past<=60)&(S.sum(1)==2)].astype(int)
    adj=pairs.T@pairs>0;np.fill_diagonal(adj,False)
    if not cycle(adj):return -1,ticks
    l,r=np.where(np.triu(adj,1))
    counts=S.sum(0)
    edges=2*(np.sqrt((counts[l]+counts[r])/96)-np.sqrt((S[:,l]&S[:,r]).sum(0)/48))
    if min(edges)<=0:return -1,ticks
    return edges.sum(),ticks
rows=[]
for i in range(128):
    M=rng.poisson(576)
    rows.append((M,*measure(8,1.5,M),*measure(12,1,M)))
if '--write' in sys.argv:np.savetxt('followup.dat',rows,fmt='%.12g')
assert np.allclose(np.loadtxt('followup.dat'),rows,rtol=1e-10,atol=1e-10)
x=np.array(rows)
mask=(x[:,1]>0)&(x[:,3]>0)
print('attempts valid range',len(x),mask.sum(),int(x[:,0].min()),int(x[:,0].max()))
m,a,p,b,q=x[mask].T
u=m/(48*a);v=m/(48*b);f=p/256;g=q/256
for label,t in [('width8',a),('width12',b),('inferred8',u),('inferred12',v),('clock8',f),('clock12',g),('count_only',m-m),('contrast',u-v),('clock_contrast',f-g),('paired_error',u-v-f+g)]:
    print(label,'mean SE %.9f %.9f'%(t.mean(),t.std(ddof=1)/np.sqrt(len(t))))
