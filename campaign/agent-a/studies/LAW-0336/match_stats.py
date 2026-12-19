"""Paired Student half-widths over the four independent orders."""
import numpy as np
from scipy.stats import t
a=np.loadtxt('match.dat')
assert a.shape==(72,26) and np.isfinite(a).all()
def show(tag,v):
    print(tag,'mean',*np.round(v.mean(0),7),'half95',*np.round(t.ppf(.975,3)*v.std(0,ddof=1)/2,7))
for i in (0,1):
    for m in (8,16,32):
        A,S,B=[a[(a[:,2]==i)&(a[:,1]==m)&(a[:,3]==v)] for v in (0,1,2)]
        assert all(np.array_equal(x[:,0],np.arange(4)) for x in [A,S,B])
        print('rank mode, m',i,m,'maximum design condition',max(S[:,4]))
        for title,x in [('analytic',A),('order',S),('bin',B)]:
            show(title+' consistency, cubic and gains',x[:,10:19])
        for title,x,y in [('order-analytic',S,A),('order-bin',S,B)]:
            g=x[:,12:19]-y[:,12:19]
            show(title,g)
            e=np.max(abs(g.mean(0)));f=np.max(abs(g.mean(0)/y[:,12:19].mean(0)))
            print('max absolute, relative and joint pass',e,f,e<.05 and f<.05)
