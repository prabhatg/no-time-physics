"""Exploratory only. Count windows closing at center before launch, after pulse."""
import contextlib, io, runpy
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    wave=runpy.run_path('wave.py')
avg,projected,area,echo,passes=[wave[k] for k in ('avg','projected','area','echo','passes')]
windows=np.array([[-.99,-.01],[-.5,-.01],[-.99,-.45],[-.8,-.2]])
width=np.diff(windows).ravel()
d=np.column_stack((np.ones(4),windows.mean(axis=1),windows.prod(axis=1),width**2))
print('condition %.5f'%np.linalg.cond(d))
def read(count,fit_gain):
    with np.errstate(invalid='ignore',divide='ignore'):
        z=width[:,None]**2*(1-np.sqrt(count[...,1:]/count[...,:1]))
        if fit_gain:
            tmp=np.linalg.inv(d)@z
            gain=1-tmp[...,3,:].mean(axis=-1)
            z=(z-(1-gain)[...,None,None]*width[:,None]**2)/gain[...,None,None]
        a,b,c=np.moveaxis(np.linalg.inv(d[:3,:3])@z[...,:3,:],-2,0)
        t=b/4+np.sqrt(a+(b/4)**2)
        j=a+b*t+c*t*t
        h=(b+2*c*t)/4
        use=4 if fit_gain else 3
        valid=(np.all(count[..., :use,:]>0,axis=(-2,-1))&np.all(z[..., :use,:]>0,axis=(-2,-1)))[...,None]&(a>0)&(j>0)
        return np.where(valid,np.sqrt(a),np.nan),np.where(valid,t+h+np.sqrt(j+h*h),np.nan)
rng=np.random.default_rng(369523)
for mode in ['wave','reverse']:
    # Reverse rival is only required over its linear extension down to 1.01.
    ref=echo(mode)
    spatial=np.sqrt(projected(area(2,mode)))
    signal=[]
    for (p,q),w in zip(windows,width):
        h=avg(2+p,w,mode,48)
        z=projected(h)/w**2
        assert max(z)<1 and min(z)>0
        signal.append(np.r_[1,(1-z)**2]*(w/.6)**4)
    for N in [10**7,10**9]:
        for gain in [1.,1.01]:
            means=N*np.array(signal)
            means[:,0]*=gain
            raw=rng.poisson(means,(2048,4,4))
            ticks=rng.poisson(N*ref,(2048,3))/N
            for fit in [False,True]:
                if fit or gain==1:
                    l,t=read(means,fit)
                    assert max(abs(l-spatial))<1e-9 and max(abs(t-ref))<1e-9
                l,t=read(raw,fit)
                print(mode,N,gain,fit,'length',passes(l,spatial),'echo',passes(t,ticks))
