"""Calibrate two clocks on a static diamond, then score shared order records."""
from bisect import bisect_left
import numpy as np
from diamond import sprinkle
from output import axes,finish,save_table

def order_record(y,x):
    # Position and numerical null separations never enter either clock.
    # The two sorted ranks encode the entire order: (i,j)<(k,l) iff i<k and j<l.
    second=np.argsort(np.argsort(y-x))
    return second[np.argsort(y+x)]

def chain_height(record):
    tails=[]
    for value in record.tolist():
        j=bisect_left(tails,value)
        if j==len(tails):
            tails.append(value)
        else:
            tails[j]=value
    return len(tails)

def matrix_height(record):
    heights=[]
    for j,v in enumerate(record):
        heights.append(1+max((heights[i] for i in range(j) if record[i]<v),default=0))
    return max(heights,default=0)

def draw(rho,seed,b,law,n):
    rng=np.random.default_rng(seed)
    pairs=[]
    for j in range(n):
        record=order_record(*sprinkle(rng,rho,b,law))
        if j==0:
            subset=record[::max(1,len(record)//24)][:24]
            assert matrix_height(subset)==chain_height(subset)
        pairs.append((len(record),chain_height(record)))
    return pairs

def features(pairs):
    counts,heights=np.array(pairs).T
    return np.column_stack((heights,np.sqrt(counts)))

def volume(b,law):
    # Linear a is a patch of 1+1 flat spacetime, regardless of b.
    if law=='linear' or b==0:
        return .5
    H=np.log1p(b)
    return 4*np.log(np.cosh(H/2))/H**2

cases=[('linear',0.),('linear',1.),('exponential',1.),('linear',3.),('exponential',3.)]
samples=[]
rows=[]
for density_index,rho in enumerate((2000,8000)):
    base=91000+density_index*1000
    cal=draw(rho,base,0.,'linear',96)
    calibrator=features(cal)
    c=calibrator.mean(axis=0)
    for i,(n,h) in enumerate(cal):
        samples.append(dict(role='calibration',history='linear',b=0.,rho=rho,seed=base,rep=i,n=n,height=h))
    for offset,(law,b) in enumerate(cases,1):
        pairs=draw(rho,base+offset,b,law,192)
        for i,(n,h) in enumerate(pairs):
            samples.append(dict(role='test',history=law,b=b,rho=rho,seed=base+offset,rep=i,n=n,height=h))
        data=features(pairs)
        a=data.mean(axis=0)
        mean=a/c
        # Delta covariance from independent calibration and test ensembles.
        ct=np.cov(data.T)/(len(data)*np.outer(c,c))
        jc=a/c**2
        cc=np.cov(calibrator.T)/len(calibrator)*np.outer(jc,jc)
        cov=ct+cc
        diff_se=np.sqrt(cov[0,0]+cov[1,1]-2*cov[0,1])
        expected=volume(b,law)
        rows.append(dict(history=law,b=b,rho=rho,seed=base+offset,
                         H_clock=mean[0],N_clock=mean[1],target=1.,
                         signed_H_minus_N=mean[0]-mean[1],SE_H=np.sqrt(cov[0,0]),SE_N=np.sqrt(cov[1,1]),
                         SE_difference=diff_se,empirical_volume=np.mean([n for n,h in pairs])/rho,
                         continuum_volume=expected,continuum_N_ratio=np.sqrt(2*expected),
                         H_bound=abs(mean[0]-1)<.01,N_bound=abs(mean[1]-1)<.01))
save_table('observations.csv',rows)
save_table('samples.csv',samples)
# A clock missing a transfer criterion is a reportable physics outcome.
assert all(abs(r['empirical_volume']-r['continuum_volume'])<.015 for r in rows)
assert all(np.isfinite(r['SE_difference']) for r in rows)
fig,ax=axes()
rr=[r for r in rows if r['rho']==8000]
for key,label,delta,fmt in [('H','Longest chain',-.07,'o'),('N','Interval count',.07,'s')]:
    ax.errorbar(np.arange(len(rr))+delta,[r[key+'_clock'] for r in rr],
                yerr=[1.96*r['SE_'+key] for r in rr],fmt=fmt,capsize=3,label=label)
ax.set_xticks(np.arange(len(rr)),['Static','Linear ×2','Exponential ×2','Linear ×4','Exponential ×4'],rotation=12)
ax.axhspan(.99,1.01,color='#dde9ef',alpha=.65)
finish(fig,ax,'Two clocks calibrated on the same static causal diamond','Endpoint expansion factor and history','Clock reading [static proper duration = 1]')
