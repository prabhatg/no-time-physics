import numpy as np
a=np.loadtxt('diamond.dat',skiprows=1)
assert a.shape==(288,13)
for T in [12,16]:
 for D in [3,5,7]:
    group=a[(a[:,0]==T)&(a[:,2]==D)]
    assert len(group)==48
    print('T,D,mean N,H,mean double links,thick',T,D,*np.round(group[:,[3,4,7,10]].mean(axis=0),3))
    for label,i in [('min',5),('2link',8),('thick',11)]:
        keep=group[:,i]>0
        e=group[keep,i:i+2]*T/D-1
        # exclude missing from conditional errors but charge a unit loss in the last two columns
        print(label,'missing',48-len(e),'bias,H/V,rms,H/V,within10%,H/V,fullrms,H/V',
              *['%.4f'%x for x in np.r_[e.mean(axis=0),np.mean(e*e,axis=0)**.5,(abs(e)<=.1).sum(axis=0),((np.sum(e*e,axis=0)+48-len(e))/48)**.5]])
