import numpy as np
p=np.genfromtxt("panels.csv",names=True,delimiter=",")
assert len(p)==984
v=['bare','row','model','past']
def stat(x):return f'{x.mean():.6f}({np.std(x,ddof=1)/np.sqrt(len(x)):.5f})'
print('q age trials zero2 direct, bare row model past (mean plus SEM), halves, |B| mean, |mean B|')
totals=np.zeros((3,4),int)
for q,n in [(100,256),(400,64),(1600,8)]:
    for t in (1,3,6):
        a=p[(p['q']==q)&(p['T']==t)]
        assert len(a)==n
        b=a['magRe']+1j*a['magIm']
        print(q,t,n,sum(a['two']==0),sum(a['direct']),*(stat(a[k]) for k in v),*(format(a[k].mean(),'.5f') for k in ('half1','half2')),stat(abs(b)),format(abs(b.mean()),'.5f'))
        e=np.asarray([a[k].mean()-1 for k in v])
        sem=np.asarray([a[k].std(ddof=1)/np.sqrt(n) for k in v])
        totals+=np.array([abs(e)<.01,abs(e)<.1,abs(e)+2*sem<.1])
print('1%,10%,10% with 2 SEM',totals)
print('total events, edges',int(sum(p['N'])),int(sum(p['edges'])))
print("exploratory matched filters")
v=['rational','p1','p2','p3','p4']
totals=np.zeros((3,len(v)),int)
for q in (100,400,1600):
    for t in (1,3,6):
        a=p[(p['q']==q)&(p['T']==t)]
        print(q,t,*(stat(a[k]) for k in v))
        e=np.asarray([a[k].mean()-1 for k in v])
        sem=np.asarray([a[k].std(ddof=1)/np.sqrt(len(a)) for k in v])
        totals+=np.array([abs(e)<.01,abs(e)<.1,abs(e)+2*sem<.1])
print('1%,10%,10% with 2 SEM',totals)
