"""Conditional forecasts for 0402. Contains no measured top mass."""
from pathlib import Path
import numpy as np
import ctypes as ct
from scipy.stats import norm,qmc
from scipy.optimize import brentq
from numpy.ctypeslib import ndpointer
lib=ct.CDLL(str(Path('path.so').absolute()))
array=ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
lib.run.argtypes=[array,array,ct.c_int,ct.c_int,ct.c_int]
lib.run.restype=None
def run(z,fine=1,extra=0):
    z=np.ascontiguousarray(np.atleast_2d(z),dtype='d')
    assert z.shape[1]==11
    result=np.empty((len(z),16))
    lib.run(z,result,len(z),fine,extra)
    assert np.isfinite(result).all() and np.min(result[:,[0,1,2,3,4,5,7,8,9]])>0
    return result
names='gY g2 alpha5 mb log10K matchG3 matchB EWtop poleGeV trunc split'.split()
ref=np.array([.358,.64779,.1180,4.183,19,0,0,0,0,0,0.])
width=np.array([.0005,.001,.0009,.007/1.645,1,.002,.01,.01,.30,.02,.0002])
def inputs(seed=401,n=13):
    U=qmc.Sobol(11,scramble=True,seed=seed).random_base2(n)
    draws=norm.ppf(U)
    draws[:,[4,10]]=2*U[:,[4,10]]-1
    return draws
def sample(d,rho=0,split=False,fixed=False):
    e=d.copy()
    e[:,3]=rho*d[:,2]+np.sqrt(1-rho**2)*d[:,3]
    if not split:e[:,10]=0
    if fixed:e[:,4]=0
    return run(ref+width*e)
def brief(tag,a):
    print(tag,*('%.6f'%x for x in [a.mean(),a.std(),*np.quantile(a,[.025,.16,.5,.84,.975])]))
def power(d):
    z=norm.isf(.025)
    return norm.sf(z-d)+norm.cdf(-z-d)
if __name__=='__main__':
    d=inputs()
    r=run(ref)[0]
    tags='predict pole mMS yt173 yb173 fg fy g3 Bstar Tstar ytK ybK iterations qcd1 qcd2 qcd3'.split()
    for k,v in zip(tags,r):print(k,'%.10g'%v)
    print('central pure QCD two-loop control %.6f'%run(ref,extra=1)[0,0])
    common=sample(d)
    split=sample(d,split=True)
    print('sample length, max iterations, failures',len(d),int(max(common[:,12].max(),split[:,12].max())),0)
    print('mean std p025 p16 median p84 p975')
    for label,q in [('common',common),('split',split),('rho+.5',sample(d,.5)),('rho-.5',sample(d,-.5)),
                      ('fixedK',sample(d,fixed=True)),('second_scramble',sample(inputs(402)))]:
        brief(label,q[:,0])
    for i in [2,3,4,5,6,7,10,11]:brief(tags[i],common[:,i])
    brief('split_shift_paired',split[:,0]-common[:,0])
    brief('edge_distance_1e7',(common[:,6]-common[:,5]/82)*1e7)
    print('fg fy correlation %.7f'%np.corrcoef(common[:,5],common[:,6])[0,1])
    for t in [0,.01,.05]:brief('trunc%.2f'%t,common[:,1]*np.exp(t*d[:,9]))
    high=run(ref+width*d[:256],fine=2)
    diff=np.abs(high[:,0]-split[:256,0])
    print('finer plus longer UV max diff < 1e-5 GeV',bool(diff.max()<1e-5))
    assert diff.max()<1e-5
    print('response at minus and plus width, half difference GeV')
    for name,row in zip(names,np.diag(width)):
        a,b=run([ref-row,ref+row])[:,0]
        print(name,'%.7f %.7f %.7f'%(a,b,(b-a)/2))
    print('forecast precision given independent mass measurement, target log shift .070')
    s=np.log(common[:,0]).std()
    z90=brentq(lambda z:power(z)-.90,1,6)
    for target in [0.,.05,.3,1.,2.]:
        err=np.hypot(s,target/r[0])
        print('mass SE %.3f logtotal %.7f P %.6f d90 %.6f'%(target,err,power(.07/err),z90*err))
    req=.07/z90
    print('log rms, max total for power .90, max measurement GeV if feasible','%.7f %.7f %.6f'%(s,req,np.sqrt(max(0,req**2-s**2))*r[0]))
    print('remove prior spreads, log sd, power for perfect top')
    for drop in [[3],[0],[2],[4],[9],[4,9],[4,9,7]]:
        e=d.copy()
        e[:,drop]=0
        t=np.log(sample(e)[:,0]).std()
        print('+'.join(names[i] for i in drop),'%.7f %.6f'%(t,power(.07/t)))
    print('design scores Gaussian compression, no observations, reference log rms .10')
    for err in [s,req]:
        for delta in [0,.07]:
            a=(.10/err)**2
            print('%.7f %.2f %.7f'%(err,delta,np.sqrt(1+a)*np.exp(-.5*(delta/err)**2*a/(1+a))))
