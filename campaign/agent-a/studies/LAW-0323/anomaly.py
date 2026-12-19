from curved import *
from scipy.special import softmax,j0
from scipy.stats import sem
def read(n):
    A=np.loadtxt('curved%d.dat'%n)
    return A.reshape(9,64,-1)
allA=np.stack([read(i) for i in (50,100,200)])
def contrast(v):
    return (v[1::2]-v[2::2])/2
L=np.array([template(a,k,1) for a,k in profiles[1:]])
print('L plus',fmt(L))
for n,A in zip((50,100,200),allA):
    print('n',n,'flat old and local per event',fmt(A[0,:,11:13].mean(0)/n))
    for i in (11,12,13,14,16,17,21,22):
        g=A[:,:,i];D=contrast(g)
        score=L@D/(L@L)
        even=((g[1::2]+g[2::2])/2-g[0]).mean(0)
        print(i,'c SE even SE',fmt([score.mean(),sem(score),even.mean(),sem(even)]))
    # Fit three competing templates on independent first-half data; score the four paired profiles.
    d=contrast(A[:,:,11]);s=contrast(A[:,:,5])
    amps=np.array([a for a,k in profiles[1:]])
    for name,reg in [('null',np.zeros((4,0))),('Liouville',L[:,None]),('BD',s[:,:32].mean(1)[:,None]),('local',np.c_[amps,amps**2])]:
        y=d[:,:32].mean(1)
        b=np.linalg.lstsq(reg,y,rcond=None)[0]
        pred=reg@b if name!='BD' else s[:,32:].mean(1)*b[0]
        err=np.sqrt(np.mean((pred-d[:,32:].mean(1))**2))
        r=d[:,:32]-(reg@b)[:,None]
        print(name,'k AIC RMSE',fmt([len(b),r.size*np.log((r*r).mean())+2*len(b),err]))
    qdata=[]
    for j,block in enumerate(A):
        a,k,sg=block[0,:3]
        w=softmax(-block[:,11]);v=softmax(-block[:,11]-.05*block[:,5])
        f=block[:,4]
        r=(v-w)@f
        se=np.linalg.norm(v*(f-v@f)-w*(f-w@f))
        ref=green(a,k,sg,1,256);fine=green(a,k,sg,1,512)
        if not a:assert abs(fine-j0(np.sqrt(2))/2)<1e-6
        z=block[:,20]
        qdata.append([j,1/(v@v),r,se,z.mean(),sem(z),fine,ref-fine,block[:,7].mean(),block[:,10].mean()])
        print('profile ESS action shift SE KG SE continuum grid-diff S loss',fmt(qdata[-1]))
    print('no modes',sum((A[:,:,7]==0).ravel()))
for j in range(9):
    a=allA[:,j];x=np.log([50,100,200])/2
    slope=(x-x.mean())/np.sum((x-x.mean())**2)
    C=3*np.einsum('i,ijk->jk',slope,a[:,:,7:10])
    beta=np.polyfit(2*x,np.log(a[:,:,10].mean(1)),1)
    threshold=np.exp((np.log(.001)-beta[1])/beta[0])
    print('profile c SE cutoffs echo exponent threshold',j,fmt([C[:,0].mean(),sem(C[:,0]),*C[:,1:].mean(0),beta[0],threshold]))
