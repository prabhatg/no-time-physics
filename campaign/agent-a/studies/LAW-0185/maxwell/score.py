import numpy as np
from moments import row,a,c
weights=np.loadtxt('calibration.dat')
C=weights.mean(0)
W=2*c*a/C
def fmt(x):return ' '.join('%.8g'%t for t in np.atleast_1d(x))
print('C',fmt(C))
print('SE',fmt(weights.std(0,ddof=1)/len(weights)**.5))
print('signed coefficients',fmt(W))
data={}
for line in open('responses.dat'):
    d,kind,N,rep,name,*vals=line.split()
    data.setdefault((int(d),kind,int(N)),{}).setdefault(name,[]).append(list(map(float,vals)))
for (d,kind,N),z in data.items():
    print('sample',d,kind,N)
    for name in ['bare','smear']:
        x=np.array(z[name])
        g=x.mean(0)
        if d==2:
            print(name,'E long',fmt([g[4],g[-1]/g[4]]))
        else:
            print(name,'E B B/E boost/E wave/E long',fmt([g[4],g[5],g[5]/g[4],g[7]/g[6],g[8]/g[4],g[-1]/g[-2]]))
            print('positive fields per trial',int(np.sum((x[:,4]>0)&(x[:,5]>0))),len(x))
    if d!=4:continue
    X=np.stack([np.array(z[k])[:,4:9] for k in ['bare','n3','n4','n5']])
    r=W@X.transpose(1,0,2)/(16*c)
    print('signed E B raw_y boost wave',fmt(r.mean(0)))
    print('trial std',fmt(r.std(0,ddof=1)))
    print('trial se',fmt(r.std(0,ddof=1)/len(r)**.5))
    print('passes signs10%, wave10%',int(np.sum(np.max(abs(r[:,:2]-[1,-1]),axis=1)<.1)),int(np.sum(abs(r[:,4])<.1)))
    R=np.array([row(N,n,kind) for n in range(2,6)],float)
    print('ideal signed E B finite mean',fmt(a@R))
    cal=np.std((a/C*weights)@R,axis=0,ddof=1)/len(weights)**.5
    print('calibration se on finite signed mean',fmt(cal))
    print('n=2..5 approx theory E/observed E',fmt((C*8*R[:,0])/X[:,:,0].mean(1)))
