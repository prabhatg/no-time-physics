"""Aggregate per-history rows, using paired estimators for shapes."""
import numpy as np
from shared import Ns,volume
from shape import R,geometry
from math import pi
import sys
a=np.genfromtxt(sys.argv[1],names=True,dtype=None,encoding='utf8')
def sample(d,n,cut,shape='flat'):
    b=a[(a['d']==d)&(a['n']==n)&(a['cut']==cut)&(a['shape']==shape)]
    assert np.array_equal(b['r'],np.arange(12))
    return b
def se(x):return x.std(ddof=1)/np.sqrt(len(x))
def pair(x):return '%.6f %.6f'%(x.mean(),se(x))
def area(n):return 4*pi*R*R*(n/volume(4))**.5
def trend(d,c):
    x=sample(d,128,c)['S'];y=sample(d,512,c)['S']
    print(d,c,'endpoint ratio %.6f power %.6f log-slope %.6f'%(y.mean()/x.mean(),
           np.log(y.mean()/x.mean())/np.log(4),(y.mean()-x.mean())/np.log(4)))
def shape(n,c):
    b=sample(4,n,c)
    S=b['S']
    for j,(label,h) in enumerate([('u',.36),('v',.18)]):
        p=sample(4,n,c,label+'+');q=sample(4,n,c,label+'-')
        assert np.all(p['m']==b['m']) and np.all(q['m']==b['m'])
        assert np.all(p['inner']==q['inner'])
        t=np.eye(2)[j]*h
        A,V,B=(geometry(*t)-geometry(*(-t)))/(2*h)
        g=(p['S']-q['S'])/(2*h)
        E=j*2*R*R/5
        print(n,c,label,pair(g),'%.6f'%(S.mean()*A),pair(g-S*A),
           pair(g-S*E),pair(g-S*(E+2*V/3)),pair(g/area(n)/A))
print('d n cut m j k meanS SE S/area norm-leak nonzero-center-witness')
for d,cuts in [(2,['sy','2','full']),(4,['.5','1','1.5','full'])]:
    for c in cuts:
        for n in Ns:
            b=sample(d,n,c)
            print(d,n,c,'%.2f %.2f %.2f'%(b['m'].mean(),b['outer'].mean(),b['inner'].mean()),
                  pair(b['S']),'%.7f %.7f'%(b['S'].mean()/area(n) if d==4 else 0,b['leak'].mean()),
                  sum(b['witness']>1e-7))
        trend(d,c)
print('paired shape by n cut axis, g SE, area-pred, g-minus-area SE, conditional balance raw SE, corrected SE, eta_response SE')
for n in Ns:
    for c in ['.5','1','1.5']:shape(n,c)
print('d n valid flat cost SE max fd5 error max fd7 error')
for d,c in [(2,'sy'),(4,'1')]:
    for n in Ns:
        b=sample(d,n,c)
        b=b[b['cost']>0]
        print(d,n,len(b),pair(b['cost']),'%.8f %.8f'%(abs(b['sec5']-b['cost']).max(),
            abs(b['sec7']-b['cost']).max()))
print('n512 cut species eta inferred G/ell^2 M^2 ell^2 projected planar nats/molecule inferredG/heatG')
for c in ['.5','1','1.5']:
    S=sample(4,512,c)['S'].mean()
    for j in [1,2,10]:
        eta=j*S/area(512)
        print(c,j,*('%.7f'%x for x in [eta,1/(4*eta),eta/(2*pi),eta/(np.sqrt(3)/10),j/(12*eta)]))
b=sample(4,512,'1')
print('v<0 required occupation per |v|',pair(b['S']*.4*R*R/b['cost']))
print('dS/d(-v) plus one unit of occupation derivative',pair((sample(4,512,'1','v-')['S']-
      sample(4,512,'1','v+')['S'])/.36+b['cost']))
print('law172 finite ceilings',*('%.7f'%(1+np.log(np.sqrt(n-1)/2)) for n in Ns))
