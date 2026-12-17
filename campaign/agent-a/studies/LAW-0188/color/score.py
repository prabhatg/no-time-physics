import numpy as np
from su import a,var,B
from scipy.integrate import quad
t=np.genfromtxt('records.log',names=True);v=np.genfromtxt('influence.log',names=True)
h=np.genfromtxt('extra.log',names=True)
den=lambda q:quad(lambda x:(1-x*x)**.5*np.exp(B*x)*x**q,-1,1,epsabs=1.e-12,epsrel=1.e-12)[0]
assert abs(den(1)/den(0)-a)<1.e-11 and abs(den(2)/den(0)-var-a*a)<1.e-11
print('mean squareMean var double derivative commutator')
def show(*items):
    print(*[('%.8g'%s) if not isinstance(s,str) else s for s in items])
show(a,var+a*a,var,a*a,a*var,12*(a/B)**2)
print('d n edges selected small allFaces chosenFraction cycle flat overHalf(dt,dx,selectedDt,selectedDx)')
for d in [2,4]:
    for n in [128,256,512]:
        ix=(t['d']==d)&(t['n']==n)
        x=t[ix];y=v[ix]
        sm=lambda name:x[name].sum()
        sv=lambda name:y[name].sum()
        e=sm('edges');s=sm('selected')
        show(d,n,e,s,sm('small'),sm('faces'),s/sm('faces'),sv('cycle'),sv('flat'),sm('longT')/e,sm('longX')/e,sm('longFT')/s,sm('longFX')/s)
        def est(k,m):
            z=(sm(k)-x[k])/(sm(m)-x[m])
            return '%.7g ± %.3g'%(sm(k)/sm(m),z.std()*np.sqrt(11))
        print('mean',est('sumW','selected'),'meanSquare',est('sumW2','selected'),
              'other',est('sumDiscarded','unusedFaces'))
        print('pairs',int(sm('pairs')),'D',est('sumD','pairs'),'rivalAbs',sm('absDr')/sm('pairs'))
        print('nested',int(sm('double')),'W',est('sumOuter','double'),'rival',est('sumOuterRival','double'))
        print('first pulse trials / hits later / no direct edge / interior / remote flips',*map(lambda k:int(sm(k)),['pulse','hitStrict','hitSansEdge','hitInside','flippedRemote']))
        print('all masks. remote tests',int(sv('remote')),'max Ward %.4g FD %.4g'%(y['ward'].max(),y['derivative'].max()))
        extra=h[(h['d']==d)&(h['n']==n)]
        assert len(extra)==sv('unknown')
        for c,key in [('','later'),('I','inside')]:
            ext=sv('missing'+c)
            assert ext==extra[key].sum()
            assert np.all(np.isfinite(extra['mean']))
            sig=sv('certified'+c)+ext
            hidden=sv('rootOdd'+c)
            total=sv(key)
            positive=sv('signal'+c)
            negative=2*(extra[key]*extra['mean']).sum()
            assert sig+hidden<=total
            print(key,'total flipped rootHidden visible trialsWithVisible absoluteSignal signedPulse',
                  int(total),int(sig+hidden),int(hidden),int(sig),int(((y['certified'+c]+y['missing'+c])>0).sum()),
                  '%.8g %.8g'%(positive-negative,-positive-negative))
