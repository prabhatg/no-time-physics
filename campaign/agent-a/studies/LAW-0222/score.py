import numpy as np
from finite import A,est,pi,calc,show,f
import math
data=np.genfromtxt('sprinkle.csv',delimiter=',',names=True,dtype=int)
def mean(a):return A(int(sum(a)))/len(a)
def stat(x):return f'{np.mean(x):.7g} ± {np.std(x,ddof=1)/np.sqrt(len(x)):.5g}'
assert not data['boost_disagreements'].sum()
assert (sum(data[k] for k in ['links','one','two','three','more'])==data['events']).all()
print('numerical sample mean ± SEM, deterministic interval arithmetic on recorded integers')
for q in (100,10000):
    for t in (1,3,6):
        a=data[(data['q']==q)&(data['age']==t)]
        l=a['links']
        assert list(a['trial'])==list(range(256 if q==100 else 32))
        b=-4*math.sqrt(q/6)*(-1+l-9*a['one']+16*a['two']-8*a['three'])/6
        print(q,t,len(l),'events',sum(a['events']),'links',stat(l),'empty',sum(l==0),'local',stat(b))
        c=pi*A(6*q).sqrt()
        show('inverse pooled /2, empty diamonds, E L² upper',c/mean(l),sum(a['diamond_events']==0),calc(q,t)+4*calc(q//2,t)**2)
        for k,x in enumerate([*np.split(a,2),a]):
            n=mean(x['diamond_events'])
            e=mean(x['diamond_links'])
            y,r=est(n,e,q)
            show(('first','second','pooled')[k],'n,links,y,tail/true,passes 1%,10%',n,e,y,r,abs(r-1)<.01,abs(r-1)<.1)
        # Post hoc finite-density check. Trial roots parametrized by H_fit²/H²,
        # q' = q / ratio². At fixed observed n solve F(y)=3n/(4πq').
        # Search on grid. See Ratio.lean for strictness at fixed n.
        def residual(r):
            q1=A(q)/r**2
            u=3*n/(4*pi*q1)
            lo,hi=A(0),A(1)
            for _ in range(130):
                m=(lo+hi)/2
                if f(m)<u:lo=m
                elif f(m)>u:hi=m
                else:break
            y=lo.union(hi)
            return calc(q1,((1+y.sqrt())/(1-y.sqrt())).log(),diamond=True)-e
        for k in [0.7,.9,.99,1.01,1.1,1.3]:
            show('finite residual at',k,residual(A(str(k))))
        lo,hi=A('.3'),A(2)
        assert residual(lo)>0 and residual(hi)<0
        for _ in range(13):
            m=(lo+hi)/2
            if residual(m)>0:lo=m
            else:
                assert residual(m)<0
                hi=m
        show('unique finite root bracket',lo,hi)
