"""Signed rectangular source probes on a common enlarged order."""
from history import ck,log,np
rng=np.random.default_rng(31502)
N=256;reps=4096;delta=.25;scale=delta**2/8
for T in [2,4]:
    for L in [T/4,T/2]:
        for d in [4,16]:
            # two rectangles and their eight forced probes.
            corner=np.array([(i+x,j-x) for x in [0,L] for i in [0,T] for j in [0,T]])
            sign=np.array([1,-1,-1,1])
            wt=np.array([np.r_[sign,0*sign],np.r_[0*sign,sign],np.r_[sign,-sign]])
            lo=corner.min(0)-T/2;hi=corner.max(0)+T/2
            vis=[];counts=[];est=[]
            for k in range(N):
                pts=rng.uniform(lo,hi,size=(rng.poisson(d*np.prod(hi-lo)/2),2))
                prod=(np.vstack((corner,pts))[None,:,:]<corner[:,None,:]).all(axis=2)
                p=wt@prod
                a,b=((pts>x)&(pts<np.array(x)+T) for x in [[0,0],[L,-L]])
                a=a.all(1);b=b.all(1)
                direct=np.array([a.sum(),b.sum(),(a^b).sum()])
                cost=(wt**2).sum(1)+(p[:,:8]**2).sum(1)
                ck((p[:,8:]**2).sum(1),direct)
                v=np.exp(-scale*(direct+cost))
                # Contrast of + and - opposite histories, common drive zero.
                ck(-np.log(v)/scale-cost,direct)
                spin=np.prod(np.cos(wt*delta/2),axis=1)*np.prod(np.cos(p*delta/2),axis=1)
                # independent ancilla resets at each of three settings
                clicks=rng.binomial(reps,(1+v)/2)
                obs=2*clicks/reps-1
                log('run',T,L,d,k,*direct,*clicks)
                counts.append(direct);vis.append(np.r_[v,spin])
                if np.any(obs<=0):est.append([np.nan]*3);continue
                x,y,z=-np.log(obs)/scale-cost
                h=(x+y-z)/2
                if min(x,y,z,h)<0 or h>min(x,y):est.append([np.nan]*3);continue
                t=np.sqrt((x+y)/d)
                est.append([t,t-np.sqrt(2*h/d),h])
            mu=d*T*T/2;ov=d*(T-L)**2/2
            avg=np.array([mu,mu,2*(mu-ov)])
            free=np.exp(-scale*cost+avg*np.expm1(-scale))
            spin0=np.prod(np.cos(wt*delta/2),axis=1)*np.prod(np.cos(p[:,:8]*delta/2),axis=1)
            sp=spin0*np.exp(avg*(np.cos(delta/2)-1))
            v=np.array(vis)
            err=v.std(axis=0,ddof=1)/np.sqrt(N)
            assert np.all(abs(v.mean(0)-np.r_[free,sp])<6*err+1e-8)
            log('visibility',T,L,d,*cost,*v.mean(0),*err,*free,*sp)
            a,b,z=np.array(counts).T
            t=np.sqrt((a+b)/d);l=t-np.sqrt((a+b-z)/d)
            e=np.array(est);ok=np.isfinite(e[:,0])
            def stats(x,v):return (x.mean(),x.std(ddof=1)/np.sqrt(len(x)),np.sqrt(np.mean((x-v)**2)))
            log('summary T L density valid direct-clock direct-length finite-clock finite-length',T,L,d,ok.sum(),*stats(t,T),*stats(l,L),*stats(e[ok,0],T),*stats(e[ok,1],L))
