from search import *
rng=np.random.default_rng(200)
for m in range(120):
    X=rng.normal(0,3,size=8)
    X[1:]*=rng.uniform(.1,1)
    c=X/kk
    ok,c,y=search(c)
    if ok:
        f,v=dense(c,N=1024)
        print(m,'%.6f %.6f %.6f'%(y[-1]**.5,f,v),' '.join('%.9f'%x for x in c),flush=True)
    else:
        print(m,'fail',flush=True)
