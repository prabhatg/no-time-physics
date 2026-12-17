"""Constituent separation after j transfer slices from local mixed source.
On each field square the amplitude and average over source and outgoing COM."""
import numpy as np
import sys
Y=np.vstack([np.fromfile(sys.argv[1]+'/'+str(i)+'.bin',dtype='<f8').reshape(96,-1) for i in range(2)])
L=5;N=L**4
s=np.arange(N)
X=np.indices((L,)*3)
d=np.sqrt((np.minimum(X,L-X)**2).sum(0)).ravel()
h=((X!=0).sum(0)>1).ravel()
rms=lambda x:np.sqrt(np.mean(x*x))
for a in range(4):
    for j in range(3):
        # Destination coordinates for each source time and all relative offsets.
        x=np.indices((L,)*4).reshape(4,-1)
        y=np.insert(X.reshape(3,-1),a,j,axis=0)
        idx=np.ravel_multi_index(tuple(x[:,:,None]+y[:,None,:]),(L,)*4,mode='wrap')
        profiles=[]
        for row in Y:
            C=row[2+N:].reshape(N,N)[s[:,None],idx].reshape(N,L,L,L)
            f=np.fft.fftn(C,axes=(1,2,3))
            profiles.append(np.fft.ifftn(np.mean(abs(f)**2,axis=0)).real.ravel())
        for kind,b in zip(('cold','hot','pool'),[slice(0,96),slice(96,None),slice(None)]):
            ld=Y[b,0];w=np.exp(-2*(ld-ld.min()))
            P=np.average(np.array(profiles)[b],axis=0,weights=w);P/=P.sum()
            assert np.min(P)>0
            u,v=[P[d==k].mean() for k in (1,2)]
            assert u>v
            e=1+np.log(u/P)/np.log(u/v);e[d==0]=0
            z=[P[0],np.sqrt(P@d**2),np.sqrt(P@e**2),rms((e-d)[h]),rms((e-d)[h]/d[h]),max(abs((e-d)[h]/d[h]))]
            print(kind,a,j,*['%.7g'%q for q in z])
