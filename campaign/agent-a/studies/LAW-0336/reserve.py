from layers import opt,grid,np
from hashlib import sha256
opts=[(6,False),(48,False),(48,True),(96,False),(96,True),(192,False),(192,True)]
vs=[];cost=[]
for n,flag in opts:
    v,s,C=opt(n,flag)
    vs.append(list(map(float,v)))
    digest=sha256(' '.join(map(str,v)).encode()).hexdigest()
    cost.append(float(C))
    print(n,flag,'element %.9g norm2 %.10g'%(s,C),digest,flush=True)
data=[]
for rho in (65536,262144):
    Q=range(1,9)
    a=grid(320,vs,rho,Q)
    b=grid(512,vs,rho,Q)
    print('max change',rho,abs(a-b).max(),flush=True)
    if rho==262144:
        refined=grid(680,vs,rho,Q)
        print('refinement 512 to 680',abs(b-refined).max())
        print('per rule',abs(b-refined).max(axis=(1,2)))
        b=refined
    for (n,f),c,y in zip(opts,cost,b):
        error=abs(y-1).max()
        gap=abs(y[:,0]-y[:,1]).max()
        print(rho,n,f,'worst and split %.7g %.7g'%(error,gap),'both',c<=402 and max(error,gap)<.05)
        for q,p in zip(Q,y):data.append([rho,n,int(f),c,q,*p])
np.savetxt('reserve.dat',data,fmt='%.10g')
