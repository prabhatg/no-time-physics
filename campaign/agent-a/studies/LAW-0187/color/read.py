import numpy as np
def fundamental(l):
    x=np.exp(2j*np.pi*np.arange(l)/l)
    a,b=np.meshgrid(x,x)
    c=(a*b).conj()
    z=(a+b+c).real/3
    w=abs((a-b)*(a-c)*(b-c))**2/6*np.exp(2*z)
    return np.average(z,weights=w)
a=fundamental(128)
assert abs(a-fundamental(256))<1e-13
print('2D torus control aF %.11g, finite area correction upper %.6g'%(a,2*(np.exp(2)-1)*(np.sqrt((np.exp(2)-1)/9))**230))
def fmt(x):return '%.7g'%x
def load(where,start):
    x=np.genfromtxt(where+'_%d.dat'%start,names=True)
    assert len(x)==96
    print(where,start,'accept, plaquette per quarter, highest equivalent split error',
          *map(fmt,[x['accept'].mean(),*x['plaq'].reshape(4,-1).mean(1),max(x[s+'_error'].max() for s in ['cell','direct'])]))
    for s in ['cell','direct']:
        w=np.exp(-x[s+'_ld'])
        print(s,'ESS',fmt(w.sum()**2/(w@w)),'weighted W11',fmt(w@x[s+'_W1t1']/w.sum()))
    return x
def score(x,d):
    out={}
    for tag in ['cell','direct']:
        f=lambda name:x[tag+'_'+name]
        w=np.exp(-f('ld'));w/=w.sum()
        mean=lambda name:w@f(name)
        def add(k,v):out[tag+'_'+k]=v
        add('plaq',w@x['plaq'])
        add('plaqShift',w@x['plaq']-x['plaq'].mean())
        # A uniform-density disconnected subtraction at momentum zero.
        for t in ['0','1','2']:
            for k in ['move','stay','light','C0t','CPt','FPt']:
                add(k+t,mean(k+t))
            add('F0t'+t,mean('F0t'+t)-8*mean('rho')**2)
        for k in ['C0t','CPt','F0t','FPt']:
            ratio=out[tag+'_'+k+'1']/out[tag+'_'+k+'0']
            add(k+'Ratio',ratio)
        add('lightRatio',mean('light1')/mean('light0'))
        for r in (['1'] if d==4 else ['1','2','3']):
            for t in ['1','2']:
                xw=f('W'+r+'t'+t)
                a1=w@xw
                shift=a1-xw.mean()
                add('W'+r+t,a1);add('dW'+r+t,shift)
                if d==2:add('controlW'+r+t,a**(4*int(r)*int(t))+shift)
                b=mean('B'+r+'t'+t)/mean('B'+r+'t0')
                add('B'+r+t,b)
                if t=='1':
                    assert b>0
                    add('lag'+r,-np.log(b))
                    add('cluster'+r,b/(mean('light1')/mean('light0'))**2-1)
    for key in ['plaq','W11','B11','C0tRatio','CPtRatio','F0tRatio','FPtRatio']:
        out['cell-minus-direct_'+key]=out['cell_'+key]-out['direct_'+key]
    return out
def report(x,d,glance=False):
    res=score(x,d)
    ix=np.arange(len(x))
    blocks=[score(x[ix//8!=j],d) for j in range(len(x)//8)]
    for k,m in res.items():
        if glance and k.split('_')[-1] not in ('plaq','C0tRatio','F0tRatio','B11','W11','FPtRatio','B31','controlW11'):continue
        err=np.std([z[k] for z in blocks])*np.sqrt(len(blocks)-1)
        print(k,fmt(m),fmt(err))
print('Original four-dimensional runs, diagnostics only')
for start in [0,1]:load('d4',start)
for d,name in [(4,'longd4'),(2,'d2')]:
    rows=[]
    for start in [0,1]:
        z=load(name,start);rows.append(z)
        report(z,d,True)
    print('pooled',d)
    report(np.concatenate(rows),d)
