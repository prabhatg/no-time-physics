import numpy as np
A=np.loadtxt('chains.dat').reshape(5,3,20,12)
B=np.loadtxt('blocks.dat').reshape(5,3,60,20,5)
def peak(x,y):
    j=np.argmax(y)
    if 0<j<19:
        a,b,c=np.polyfit(x[j-1:j+2],y[j-1:j+2],2)
        if a<0 and x[j-1]<=-b/(2*a)<=x[j+1]:return -b/(2*a)
    return x[j]
rows=[];points=[]
for a,b in zip(A,B):
    n,e=a[0,0,:2]
    u=a[0,:,4];x=u*n*e*e
    t=1.66+(4.09/e-27.77)/n
    sig=np.linalg.norm([.03,.50/n/e,2.45/n])
    S,W,L,R,O=b.mean(axis=1).transpose(2,0,1)
    C=(W-S*S)*u*u
    link=L/(n*(n-1)/2)
    chi=(R-L*L)/n**2
    f=O/(n*(n-1)/2)
    p=peak(x,C.mean(0))
    ps=[peak(x,z) for z in C]
    j=np.argmax(C.mean(0))
    print('N eps',n,e,'peak, expected, sigma, z, chain SE',*['%.5g'%k for k in [p,t,sig,(p-t)/sig,np.std(ps,ddof=1)/np.sqrt(3)]])
    print('individual',np.round(ps,4),'round trips',a[:,0,7].astype(int),'ESS min peak S, C',a[:,j,[9,11]].min(0).round(2))
    print('uniform order, links first/last, capacity max, mean local acceptance at peak, min warm S ESS',np.array([f[:,0].mean(),link[:,0].mean(),link[:,-1].mean(),C[:,j].mean(),a[:,j,5].mean(),a[:,1,9].min()]).round(5))
    if e<1:points.append((p,t,sig,n,e))
    for i in range(20):
        data=np.array([S[:,i],C[:,i],link[:,i],chi[:,i],f[:,i]])
        rows.append([n,e,u[i],x[i],*data.mean(1),*(data.std(1,ddof=1)/np.sqrt(3))])
p,t,s,n,e=np.array(points).T
alpha=(p*t/s**2).sum()/(t**2/s**2).sum()
for name,model,k in [('smeared',t,0),('unsmeared',e**2*(1.66+(4.09-27.77)/n),0),('rescaled',alpha*t,1)]:
    print(name,round(np.sum(((p-model)/s)**2)+2*k,4))
print('exploratory scale',alpha)
np.savetxt('phase.dat',rows,fmt='%.10g')
rng=np.random.default_rng(3370900)
rows=[]
for line in open('orders.dat'):
    m,h,e,j,k,*p=map(float,line.split());n=int(m)
    r=np.array([np.arange(n),p]);assert np.all(np.sort(r[1])==r[0])
    midpoint=(r+.5)/n
    w=np.take_along_axis(np.sort(rng.random((2,n)),axis=1),r.astype(int),axis=1)
    bias=midpoint-(r+1)/(n+1)
    def err(w):
        a,b=midpoint-w
        return [np.mean((a+b)**2),np.mean((a-b)**2)]
    rows.append([n,h,j,k,*err(w),*err(w*w),*(np.array(err(midpoint-bias))+1/(3*(n+1)))])
X=np.array(rows)
np.savetxt('rank.dat',X,fmt='%.10g')
for n in (30,50,80):
    for hot in (True,False):
        x=X[(X[:,0]==n)&((X[:,1]==0)==hot)]
        assert len(x)==300
        a=np.sqrt(x[:,4:].mean(0))
        print('ranks',n,x[0,1],a.round(6),'within 10%',abs(a[:2]/a[4:]-1).max()<.1)
