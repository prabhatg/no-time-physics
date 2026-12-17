import numpy as np
from shared import D,Ns
from collections import defaultdict
import csv
def ms(a):
 x=np.array(a)
 return '%.7g(%.3g)'%(x.mean(),x.std(ddof=1)/np.sqrt(len(x)))
q=np.loadtxt('order.csv',skiprows=1,delimiter=',')
print('histories',len(q),'gauge spacelike ab convergence',np.max(q[:,[5,6,7,9]],axis=0))
print('comparable covers',*q[:,3:5].sum(0),'wind +/-',np.unique(q[:,8],return_counts=True))
x=np.loadtxt('charged.dat')
t=defaultdict(list)
for line in csv.DictReader(open('pair.csv')):
 t[int(line['d']),int(line['n']),int(line['band']),line['method']].append([float(line[c]) for c in 'count target bias imag mse linkBias linkMSE'.split()])
for d in D:
 for n in Ns:
    a=q[(q[:,0]==d)&(q[:,1]==n)]
    y=a[:,[10,12]]/a[:,[11,13]]
    print('case',d,n,'c0 a0 c1 a1',*[ms(v) for v in a[:,10:].T],'within1%',(abs(y-1)<.01).sum())
    for sy in ([0,1] if d==2 else [0]):
        z=x[(x[:,0]==d)&(x[:,1]==n)&(x[:,3]==sy)]
        print('SY' if sy else 'rank','global,inner,leak,diag,S,S0,diff',*[ms(v) for v in [*z[:,4:9].T,z[:,13],z[:,8]-z[:,13]]])
    for key,hist in t.items():
        if key[:2]!=(d,n):continue
        num,tar,b,im,sq,p,g=np.array(hist).T
        scale=.5 if d==2 else 1/(8*np.pi)
        print(key[2],key[3],int(num.sum()),'target,real bias,imag bias,relative RMS',ms(tar),ms(b),ms(im),ms(np.sqrt(sq)/scale),'pass',int(np.sqrt(sq.mean())<scale*.05))
        if key[3]=='raw':
            print('link bias,rmse',ms(p),ms(np.sqrt(g)))
    rng=np.random.default_rng([188,d,n])
    c=rng.poisson(n,65536)
    print('Poisson mean and variance/N',c.mean(),c.var(ddof=1)/n)
    assert abs(c.var(ddof=1)/n-1)<.05
