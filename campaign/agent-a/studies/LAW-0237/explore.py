from model import *
rng=np.random.default_rng(237)
for batch in range(5):
    size=300000
    A=rng.uniform(-5,12,size)
    B=-10**rng.uniform(-2,3,size)
    y=1+np.stack([rng.uniform(-1,1,size),rng.uniform(0,1,size)])*10**rng.uniform(-3,1,(2,size))
    y[0]=np.maximum(y[0],.05)
    h,k=1-A,1-2*A+B
    X=c*sum(U(y-1,h,k))
    d=1/y-1
    rho=X/y**2-U(d,A,B)
    j=J(d,A,B)
    v0=U(y-1,h,k)-y*J(y-1,h,k)
    f0=(X-3*c*sum(v0))/2
    L=y*(X/y**2+rho-3*U(d,A,B))+3*j
    e=3*c*J(y-1,h,k)
    r=3*j*y+2*f0
    det=L[0]*L[1]+e[0]*L[1]+e[1]*L[0]
    n=np.array([((L[1]+e[1])*r[0]-e[1]*r[1])/det,((L[0]+e[0])*r[1]-e[0]*r[0])/det])
    t=1/n-1
    w=j+(t-d)*(A+B*d)
    test=(X>0)&(np.min(rho,axis=0)>0)&(np.min(j,axis=0)>0)&(np.min(n,axis=0)>0)&(np.min(w,axis=0)>0)&(n[0]>1)
    discr=t[0]**2+(1+2*A*t[0])/B
    d0=t[0]+np.sqrt(np.maximum(discr,0))
    good=(discr>0)&(A+B*d0>0)&(J(d0,A,B)>0)&test
    print(test.sum(),np.max(discr[test]),good.sum())
    for i in np.where(good)[0][:5]:
        print(A[i],B[i],y[:,i],rho[:,i],n[:,i],d0[i])
