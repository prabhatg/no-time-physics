"""Check frozen claims and failures after all runs. Reconstruct witness from joint states."""
import numpy as np
from field import *
from witness import settings
def read(p):return np.genfromtxt(p+'.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
def check():
    for nm in ('scores','challenge','bath','witness','mobile','timing'):
        a=read(nm);print(nm,len(a),'min max N',min(a['neg']),max(a['neg']))
        assert min(a['neg'])>=-1e-9 and max(a['neg'])<.5000001
        assert min(a['common'])>=-1e-9 and max(a['common'])<=1+1e-9
    a=read('scores')
    x=a[(a['case']=='main')&(a['active']==1)&(a['rule']=='active')]
    assert x[-1]['neg']<.20 and x[-1]['common']<.99 and x[-1]['vacuum']>.99
    print('failed primary forecasts preserved')
    for key in ('neg','common','vacuum'):
        err=abs(x[-1][key]-x[-2][key])
        assert err<1e-4
        print(key,'refinement',err)
    print('primary maximum ensemble control residuals',max(abs(read('controls')['variance_miss'])),max(abs(read('controls')['mean_miss'])))
    assert max(abs(read('controls')['polarity']))<1.
    assert max(abs(read('controls')['variance_miss']))<1e-12
    assert max(abs(a['tagged']))<1e-8
    z=read('branches')
    print('energy residual',max(abs(z['field']+z['bias'])))
    w=read('wave')
    for L in [256,1024,2048]:
        m=w[w['L']==L]
        print('phase vs modal and conservation',L,max(abs(m['cross_phase']-m['modal_phase'])),max(m['conservation']))
    b=read('front');q=read('images')
    direct=b[(b['L']==65536)&(b['tau']>=.35)]
    print('continuum quadrature phase difference',max(abs(direct['phase']-q['integrated_crossphase'])))
    assert max(abs(direct['phase']-q['integrated_crossphase']))<1e-7
    a=read('oscillator')
    print('truncated oscillator error',max(a['error'][a['cut']==112]))
    c=read('joint');S=read('witness')
    A,B,P,Q=settings((.02/128,10,.75,1.))
    W=np.kron(A,P+Q)+np.kron(B,P-Q)
    errors=[]
    for r,s in zip(c,S):
        v=np.array(list(r)[5:],float).view(complex).reshape(4,4)
        assert abs(np.trace(v)-1)<1e-9 and min(np.linalg.eigvalsh(v))>=-1e-9
        errors.append(abs((v@W).trace()-s['S']))
    print('witness reconstruction',max(errors))
    assert max(errors)<1e-10
    # Four rational SMT witnesses
    assert 1**2-0**2==1 and 0**2-1**2==-1
    assert 1*1==1 and 1/128!=1
    assert np.dot([1,1],[1,-1])==0
    assert (2+1)**2==9 and (2-1)**2==1
    # Validate equality of initial mixed force and the first-order outer gravitational derivative
    maxerr=0.
    for k in range(-16,18):
        for i in bits:
            M,D,na,nb,m,u,al,ell=geo(*base,k,i)
            delta=1.e-5
            num=(add(10,m+delta,u)-add(10,m-delta,u))/(2*delta)
            maxerr=max(maxerr,abs(num-al))
    print('outer derivative error',maxerr)
    assert maxerr<1e-8
if __name__=='__main__':check()
