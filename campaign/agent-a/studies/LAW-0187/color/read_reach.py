import numpy as np
def score(x):
    out={}
    out['accept']=x['accept'].mean()
    out['plaq']=x['plaq'].mean()
    for tag in ['cell','direct']:
        f=lambda name:x[tag+'_'+name]
        w=np.exp(-f('ld'));w/=w.sum()
        mean=lambda name:w@f(name)
        def add(k,v):out[tag+'_'+k]=v
        add('weightedP',w@x['plaq'])
        for t in ['1','2']:
            add('L'+t,mean('light'+t)/mean('light0'))
            for a in ['0','P']:
                vac=24*mean('rho')**2 if a=='0' else 0
                add('ratio'+a+t,(mean('F'+a+'t'+t)-vac)/(mean('F'+a+'t0')-vac))
            for r in ['1','2','3']:
                base=f('W'+r+'t'+t)
                add('raw'+r+t,w@base)
                add('pure'+r+t,f('orbit'+r+'t'+t).mean())
                add('W'+r+t,f('orbit'+r+'t'+t).mean()+w@base-base.mean())
                b=mean('B'+r+'t'+t)/mean('B'+r+'t0')
                add('B'+r+t,b)
                add('cluster'+r+t,b/out[tag+'_L'+t]**2-1)
                if t=='1':
                    assert b>0
                    add('lag'+r,-np.log(b))
                else:
                    add('lag2minuslag1ratio'+r,b/out[tag+'_B'+r+'1']**2-1)
            if t=='1':
                v=[out[tag+'_lag'+r] for r in ['1','2','3']]
                add('rise21',v[1]-v[0])
                add('rise32',v[2]-v[1])
                add('second',v[2]-2*v[1]+v[0])
    for key in ['W11','W21','W31','B11','B21','B31']:
        out['cell-minus-direct_'+key]=out['cell_'+key]-out['direct_'+key]
    return out
def report(x,glance=False):
    res=score(x)
    ix=np.arange(len(x))
    blocks=[score(x[ix//8!=j]) for j in range(len(x)//8)]
    for k,m in res.items():
        if glance and k.split('_')[-1] not in ('plaq','accept','weightedP','B11','B21','W11','B31','W21','W31','ratio01','ratioP1'):continue
        err=np.std([z[k] for z in blocks])*np.sqrt(len(blocks)-1)
        print(k,'%.7g %.7g'%(m,err))
rows=[]
for start in [0,1]:
    x=np.genfromtxt('reachd4_%d.dat'%start,names=True)
    assert len(x)==96
    print('long axis start',start,'plaquette by quarter',*['%.5g'%a for a in x['plaq'].reshape(4,-1).mean(1)])
    for tag in ['cell','direct']:
        w=np.exp(-x[tag+'_ld'])
        print(tag,'ESS %.6g shifted-split error %.5g'%(w.sum()**2/(w@w),x[tag+'_error'].max()))
    report(x,True)
    rows.append(x)
print('long axis pooled')
report(np.concatenate(rows))
