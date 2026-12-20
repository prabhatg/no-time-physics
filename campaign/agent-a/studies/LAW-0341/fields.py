import numpy as np,subprocess,tempfile
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','fields.cpp','-o',d+'/test'],check=True)
    with open('fields.dat','w') as out:subprocess.run([d+'/test'],stdout=out,check=True)
a=np.loadtxt('fields.dat')
rng=np.random.default_rng(34109)
for r in np.unique(a[:,0]):
 for k in np.unique(a[a[:,0]==r,6]):
    b=a[(a[:,0]==r)&(a[:,6]==k)]
    assert len(b)==192
    print(int(r),k,'empty',sum(b[:,3]==0),'silent',sum(b[:,4]==0),'max residual %.5g'%max(b[:,9]))
    for name,x in zip(('link','full','edge'),b[:,[5,7,8]].T):
        z=x[rng.integers(len(x),size=(2000,len(x)))]
        print(name,'mean SD relSD boot95Mean boot95SD q05 q50 q95',*['%.7g'%y for y in [x.mean(),x.std(ddof=1),x.std(ddof=1)/abs(x.mean()),*np.quantile(z.mean(1),[.025,.975]),*np.quantile(z.std(1,ddof=1),[.025,.975]),*np.quantile(x,[.05,.5,.95])]])
