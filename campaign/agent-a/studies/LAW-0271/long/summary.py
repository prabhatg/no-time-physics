import numpy as np
from flint import arb as A,ctx
ctx.prec=140
cut=A('.1745715662')
def row(s,*args):print(s,*[x.str(9) if isinstance(x,A) else x for x in args])
def delay(j):
    g=A('.0091')
    return (1+3*j*j*(1-(-7055*g/2).exp())/(4*g)).log()/6+A('.91609647').log()/4
P=[]
for s in ['fast','small','finer','second','wide']:
    data=[list(map(A,l.split())) for l in open(s+'.data').readlines()[1:]]
    w=[r for r in data if r[0]>=4800 and r[2]<A('.05')]
    j=min(r[3] for r in w);b=min(r[4] for r in w)
    mean=sum(r[3] for r in w[-5:])/5
    first=[x for x in w if x[3]<cut]
    row(s+' n min minAll crossed first last5mean last5bound',len(w),j,b,len(first),first[0][0] if first else '-',mean,delay(mean))
    assert all(abs(r[1]/data[0][1]-1)<A('.01') for r in data)
    if s in ('finer','second'):
        prev=sum(r[3] for r in w[-10:-5])/5
        row('previous5 drain_per_H endpointBound',prev,(prev/mean).log()/(800*A('4.47985833862947e-11')),delay(w[-1][3]))
def vals(tag):return np.loadtxt(tag+'.data')
for t1,t2 in [('fast','small'),('small','finer'),('finer','second'),('finer','wide')]:
    a,b=vals(t1),vals(t2)
    x=a[a[:,0]>=4800];y=b[b[:,0]>=4800];assert np.array_equal(x[:,0],y[:,0])
    k=np.minimum.accumulate((x[:,2]<.05)&(y[:,2]<.05))
    diff=x[k,3]-y[k,3];n=len(diff)//5
    z=diff[:n*5].reshape(-1,5).mean(axis=1)
    row(t1+'/'+t2+' common_blocks max_delta',n,round(float(max(abs(z))),7))
for j in ['.114','.166','.170','.174','.18','.19']:
    row('conditional_delay_if_frozen',A(j),delay(A(j)))
