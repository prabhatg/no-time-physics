import numpy as np, json, itertools, sys
from scipy.special import kv
from math import pi,sqrt
L=2.6204687982390857
c=2*pi*pi*9
def kernel(m,k,tw,N):
    i,j=np.mgrid[-N:N+1,-N:N+1]
    val=((i!=0)|(j!=0))&(i%k==0)
    i,j=i[val],j[val]
    a=i*i/L;b=L*j*j;r=a+b
    weight=(1-2*tw*(j%2))/(pi*r)**3
    t=m*np.sqrt(r)
    F=t**3*kv(3,t)/8
    B=-t**4*kv(2,t)/8
    C=2*B+t**5*kv(1,t)/8
    ds=(b-a)/r; dz=2*i*j/r
    G=-3*F+B/2
    H=9*F-3*B+C/4-G
    return np.array([weight@v for v in (F,4*F-B/2,G*ds,16*F-4*B+C/4,
        (-12*F+3.5*B-C/4)*ds,H*ds**2+G,H*dz**2+G*2*b/r)])
def solve(d):
    v,p,s,pp,ps,ss,zz=d
    w=v-p-2*c
    w1=(w-s)/2;w2=(w+s)/2;a=-w-c-v
    A=a+4*w+9*c+pp
    B=sqrt(2)*(ps-2*s)
    C=2*(w+ss)
    D=2*(2*w1+zz)
    l=(A+C-np.hypot(A-C,2*B))/2
    u=A+C-l
    return np.array([a,w1,w2,A,B,C,D,l,u,np.minimum(l,D)]).T
def scan(N):
    bset=list(itertools.product([.3],range(1,5),[0,1]))
    fset=list(itertools.product([1,2,3,4,6,8],range(1,5),[0,1]))
    K={cfg:kernel(*cfg,N) for cfg in bset+fset}
    size=np.array([24*2**j for j in range(19)])
    left,right=[a.flatten() for a in np.meshgrid(size,size,indexing='ij')]
    budgets={}
    options=[];mask=[];stats=np.zeros(7,int)
    for idx,(b,f) in enumerate(itertools.product(bset,fset)):
        r=solve(-K[b][:,None]*left+K[f][:,None]*right)
        valid=(left%(2*b[1])==0)&(right%(8*f[1])==0)
        W=valid&(r[:,1]>1)&(r[:,2]>1)
        area=W&(r[:,3]>1)
        pair=W&(r[:,7]>1)
        ok=W&(r[:,9]>1)
        mask.append(sum((v.astype('uint8')<<i) for i,v in enumerate((valid,W,area,pair,ok))))
        stats+=np.array([len(ok),valid.sum(),W.sum(),area.sum(),pair.sum(),ok.sum(),(pair&~ok).sum()])
        for j in np.where(ok)[0]:
            count=int(left[j]+right[j])
            item=(count,-r[j,9],idx,int(j),b,f,int(left[j]),int(right[j]),r[j].tolist())
            if count not in budgets or item<budgets[count]:budgets[count]=item
    best=sorted(budgets.values())
    print('cut',N,'all integral winding area pair full shearFails',stats,'best',best[:1])
    np.savez_compressed('classification%d.npz'%N,mask=np.array(mask),kernels=np.array(list(K.values())),counts=stats)
    json.dump(best,open('budgets%d.json'%N,'w'))
    if best:
        count,neg,idx,j,b,f,nb,nf,coef=best[0]
        d=nb*(-K[b])+nf*K[f]
        U=np.array([[coef[3],coef[4],0],[coef[4],coef[5],0],[0,0,coef[6]]])
        eig,V=np.linalg.eigh(U)
        json.dump(dict(b=b,f=f,nb=nb,nf=nf,coeff=coef[:3],stress=d.tolist(),matrix=U.tolist(),
                 eig=eig.tolist(),axes=V.tolist()),open('candidate%d.json'%N,'w'),indent=2)
if __name__=='__main__':
    for N in (32,64):scan(N)
