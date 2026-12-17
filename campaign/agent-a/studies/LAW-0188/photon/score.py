import numpy as np
A=np.loadtxt('pulse.dat',skiprows=1)
def out(*terms):
    print(*('%.8g'%v if isinstance(v,(float,np.floating)) else v for v in terms))
for d in (2,4):
    for n in (128,256,512):
        a=A[(A[:,0]==d)&(A[:,1]==n)]
        assert len(a)==12
        out('order',d,n,'bridges min med max',min(a[:,5]),np.median(a[:,5]),max(a[:,5]),
            'pair trials',sum(a[:,6]),'complete slabs',sum(a[:,9]==3),'max electric leak',max(a[:,10]))
        for title,h in [('order',11),('lab',22)]:
            z=abs(a[:,h:h+11])
            out(title,'pair hits',sum(z[:,0]>1e-12),'free hits',sum(z[:,1]>1e-12),'pair mean abs',z[:,0].mean(),
                'median slab singular values',*np.median(z[:,2:5],0),'rank>=2 count',sum(z[:,3]>1e-12))
            out('random delayed rms',np.sqrt(np.mean(z[:,5]**2)),'boost change rms',np.sqrt(np.mean(z[:,6]**2)),
                'work min max',min(a[:,h+7]),max(a[:,h+7]),'defect',max(z[:,8]),'gauge',max(z[:,9]),'max steps',max(z[:,10]))
            if d==4 and n==512:
                j=z[:,0].argmax()
                out('largest pair r and abs score',j,z[j,0])
A=np.loadtxt('screen.dat',skiprows=1)
for d in (2,4):
    for n in (128,256,512):
        a=A[(A[:,0]==d)&(A[:,1]==n)]
        assert len(a)==12
        z=a.sum(0)
        if not z[3]:continue
        out('screen',d,n,'tested',z[3],'rms exact count diff',*np.sqrt(z[4:7]/z[3]),'cosine',
            z[7]/np.sqrt(z[4]*z[5]) if d==4 else 'undefined','clip',z[8],'nonzero',z[9])
        if d==4:
            for h,k in [(10,'exact'),(18,'counts')]:
                out(k,'mean pair magnitude',np.mean(abs(a[:,h])),'free hits',sum(abs(a[:,h+4])>1e-12),
                    's modes med',*np.median(a[:,h+1:h+4],axis=0),'rank>=2',sum(a[:,h+2]>1e-12))
