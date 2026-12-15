from pathlib import Path
import sys,numpy as np
np.seterr(all='ignore')
print('beta L T hot rounded_flux_bin n mean_plaquette E_P E_D vP110 vD110 vA110 vB110')
for path in sorted(Path(sys.argv[1]).glob('b*/*.obs')):
    L,T,h=map(int,path.stem.split('-'))
    a=np.loadtxt(path)
    b=np.loadtxt(path.with_suffix('.corr'))[:,3:].reshape(-1,5,T//2+1,8)
    F=np.max(abs(np.round(a[:,7:])),axis=1)
    for j in sorted(set(F)):
        mask=F==j
        c=b[mask].mean(0)
        e=np.arccosh((c[:,1]+c[:,3])/(2*c[:,2]))
        e[~np.all(c[:,1:4]>0,axis=1)]=np.nan
        v=np.sqrt(e[2]**2-e[0]**2)
        v[5:]=e[2,5:]
        v*=L/(np.sqrt(2)*2*np.pi)
        print(path.parent.name,L,T,h,int(j),sum(mask),round(a[mask,2].mean(),6),*np.round([*e[0,[0,3]],*v[[0,3,5,6]]],5))
