from gauge import *
from split import f,G
from scipy.optimize import brentq
def out(tag,*x):print(tag,*['%.11g'%v for v in x])
cases=[('L',-1),('DL',-1),('DDQL',1),('DDUQQL',4)]
def args(tag,i,w,l):
    t=[60000]*len(tag)
    if i>=0:t[i]=w
    t[-1]=l
    return t
for tag,i in cases:
    for l in [1100,60000]:
        for m in ([G,f] if i>=0 else [0]):
            t=args(tag,i,m,l);o=run(tag,t)
            out(tag,l,m,run(tag,t,order=1)[1],*o,run(tag,t,order=3)[1])
            z=run(tag,t,method='RK45',tol=3e-12)
            assert abs(o[1]-z[1])<1e-6 and abs(log(z[0]/o[0]))<1e-6
        if i<0: continue
        def shift(x):return run(tag,args(tag,i,exp(x),l))
        for target in [-.25,0,.25]:
            x=brentq(lambda u:shift(u)[1]-target,log(30000),log(1e14))
            out('tuned '+tag,l,target,exp(x),*shift(x))
    for l,m in [(60000,G if i==4 else f),(1100,G)]:
        t=args(tag,i,m,l)
        # box corners, effective boundary stress. No probability assigned.
        a=[run(tag,t,x=X+np.array(delta)*[.05,.05,.10,.04]) for delta in product([-1,1],repeat=4)]
        out('corners '+tag,l,m,min(r[1] for r in a),max(r[1] for r in a))
        for q in [30000,120000]:
            v=[q if mass==60000 else mass for mass in t]
            out('common shift '+tag,l,m,q,*run(tag,v)[:2])
