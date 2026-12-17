import numpy as np
from apparatus import D,Ns,optimum,eta,probes
data=np.loadtxt('routes.dat')
def fmt(*x):return ' '.join('%.7g'%v for v in x)
def average(roster,q,w=64,control='carry',buffer=False):
    x=np.array([probes(x,q,w,control,buffer) for x in roster])
    S,X,Y,W,H,J=x.mean(0)
    D=np.hypot(X,Y)
    # Modulus of the pooled amplitude. Jackknife may be biased near a zero.
    M=(np.sum(x,axis=0)-x)/(len(roster)-1)
    E=np.std(np.hypot(M[:,1],M[:,2]))*np.sqrt(len(roster)-1)
    return S,D,D/S,E,W,H,J
for d in D:
 for n in Ns:
    rows=data[(data[:,0]==d)&(data[:,1]==n)]
    def select(seed):
        return [(int(a),int(b),z,x,y) if a else None for a,b,z,x,y in rows[rows[:,3]==seed,4:]]
    main=select(7);alt=select(8)
    valid=[v for v in main if v is not None]
    a,b,z,x,y=np.array(valid).T
    L=(a+b).astype(int)
    print('d n valid a b minL maxL meanAbsPhase',d,n,len(valid),fmt(a.mean(),b.mean(),L.min(),L.max(),abs(z).mean()))
    print('rank Sfixed meanWork1 meanWork2 maxAbsShift',fmt(eta**(n+1),x.mean(),y.mean(),max(abs(y-x))))
    print('changed-pairs',sum(u!=v for u,v in zip(main,alt)),'other-valid',sum(x is not None for x in alt))
    print('q branch S incident conditional jackErrIncident work Hreceiver Hfull at phase zero')
    for q in (1,2):
        for name,w in [('background',64),('broad',64),('carry',1),('carry',64),('carry',256),('local',64),('separate',64),('leaked',64)]:
            print(q,name,w,fmt(*average(main,q,w,name)))
        print(q,'store',64,fmt(*average(main,q,buffer=True)))
        print(q,'tie',64,fmt(*average(alt,q)))
        print(q,'idealRotor mean(maximum intrinsic) widths 1 64 256',fmt(*[np.mean([optimum(c,q,w) for c in L]) for w in (1,64,256)]))
