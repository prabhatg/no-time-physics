"""Post-score match to the two-flavor parent ensemble."""
import numpy as np
def scores(x,long):
    out={}
    for tag in ['cell','direct']:
        f=lambda k:x[tag+'_'+k]
        w=np.exp(-2*f('ld'));w/=w.sum()
        m=lambda k:w@f(k)
        def add(k,q):out[tag+'_'+k]=q
        add('plaq',w@x['plaq'])
        for p in ['0','P']:
            c='C'+p+'t'
            for t in ['1','2']:
                add('C'+p+t,m(c+t)/m(c+'0'))
            a=m(c+'1')/m(c+'0');b=m(c+'2')/m(c+'0')
            add('defect'+p,b*(1+b)/(2*a*a)-1)
        L=m('light1')/m('light0');add('L',L)
        for r in (['1','2','3'] if long else ['1']):
            # Same-flavor static dressing includes the annihilation contraction.
            b=m('B'+r+'t1')/m('B'+r+'t0')
            add('lag'+r,-np.log(b))
            add('cluster'+r,b/L**2-1)
            if long:
                for t in ['1','2']:
                    u=f('W'+r+'t'+t)
                    add('W'+r+t,f('orbit'+r+'t'+t).mean()+w@u-u.mean())
        if long:
            for r in [1,2]:
                add('rise'+str(r),out[tag+'_lag'+str(r+1)]-out[tag+'_lag'+str(r)])
    return out
for prefix in ['long','reach']:
    data=[]
    for start in [0,1]:
        x=np.genfromtxt(prefix+'d4_%d.dat'%start,names=True)
        for tag in ['cell','direct']:
            w=np.exp(-2*x[tag+'_ld']);w/=w.sum()
            s=scores(x,prefix=='reach')
            print(prefix,start,tag,'ESS %.6g C01 %.8g CP1 %.8g'%(1/(w@w),s[tag+'_C01'],s[tag+'_CP1']))
        data.append(x)
    x=np.concatenate(data);full=scores(x,prefix=='reach')
    ix=np.arange(len(x))
    blocks=[scores(x[ix//8!=j],prefix=='reach') for j in range(len(x)//8)]
    for k,v in full.items():
        err=np.std([b[k] for b in blocks])*np.sqrt(len(blocks)-1)
        print(prefix,k,'%.8g %.5g'%(v,err))
