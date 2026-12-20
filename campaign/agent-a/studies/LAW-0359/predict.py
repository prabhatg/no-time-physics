"""Only the three return intensities enter here."""
import numpy as np
from scipy.stats import binom
from math import log,ceil
def intervals(p,l,m,e=.002,loss=.003,tv=0):
    # k*d_obs_true = displayed - error. k*(row leaving to counted states)
    # differs from displayed by additive error, weight mismatch and unobserved flux.
    u=e+1.02*tv
    v=u+1.02*loss
    assert p>v
    xs=[.5+(a-b)/(2*c) for a,b in [(m-v,l+u),(m+u,l-v)] for c in [p-v,p+u]]
    # independent row caps do not require reverse leakage bounds
    return max(0,min(xs)),min(1,max(xs)),max(0,1-(l+u)/(p-v)),min(1,(m+u)/(p-v))
def observed(b,k):return b*k/(1-b+b*k)
def test(t,q):
    null=.02+.98*observed(t,1.1)
    alt=.98*observed(q,.9)
    print('worst observed',round(null,8),round(alt,8))
    if null>=alt:
        print('overlap');return
    for n in [20,50,100,200,500,1000,2000,5000,10000]:
        k=int(binom.ppf(.95,n,null))+1
        size=binom.sf(k-1,n,null);power=binom.sf(k-1,n,alt)
        print('n cut size power',n,k,'%.8g %.8g'%(size,power))
def fmt(*x):return ' '.join('%.9f'%a for a in x)
if __name__=='__main__':
    out=[]
    for line in open('returns.dat'):
        name,*r=line.split()
        p,l,m=1-np.array(r,float)
        b=.5+(m-l)/(2*p)
        limits=intervals(p,l,m)
        out.append(name+' '+fmt(b,*limits))
        print(name,'dP dL dM B reciprocal and general',fmt(p,l,m,b,*limits))
        if name=='ref':
            for e,h,t in [(.002,.003,0),(.01,.02,0),(.002,.003,.025),(.05,.1,.1)]:
                print('e loss tv',e,h,t,fmt(*intervals(p,l,m,e,h,t)))
            for bound in limits[1::2]:test(bound,.76404)
            print('n per calibration at .002 and .01 family failure',ceil(log(600)/(2*.002**2)))
            print('pump attempts per 100 at L=.8 M=.72',100/((p-.002)/1.02-.003)/.72)
            print('loss needed for .76404 at nominal returns',p-m/.76404)
    open('prediction.dat','w').write('\n'.join(out)+'\n')
