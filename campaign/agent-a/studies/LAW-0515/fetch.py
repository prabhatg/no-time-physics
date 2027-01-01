"""DR17 public plate list, then spPlate and spZbest files. No credentials."""
import os, subprocess, hashlib
from astropy.io import fits
import numpy as np
base='https://data.sdss.org/sas/dr17/'
def get(paths):
    for p in paths:
        dst='/tmp/'+p.split('/')[-1]
        if subprocess.call(['curl','-fsSL','--connect-timeout','8','--max-time','75','--retry','3','--retry-all-errors',base+p,'-o',dst])==0:
            print('SOURCE',p,hashlib.sha256(open(dst,'rb').read()).hexdigest(),flush=True)
            return dst
    raise RuntimeError(paths)
t=fits.getdata(get(['sdss/spectro/redux/plates-dr17.fits','eboss/spectro/redux/plates-dr17.fits']))
print(t.names)
for typ in ['boss','elg']:
    plates={}
    for r in t:
        if str(r['PLATEQUALITY']).strip().lower()!='good': continue
        name=str(r['PROGRAMNAME']).strip().lower()
        if (name=='boss' if typ=='boss' else name.startswith('elg')):
            p,m=int(r['PLATE']),int(r['MJD'])
            plates[p]=min(m,plates.get(p,m))
    print(typ,len(plates),sorted(plates.items())[:12])
    for i,(p,m) in enumerate(sorted(plates.items())[:12 if typ=='boss' else 6]):
        pref=f'eboss/spectro/redux/v5_13_2/{p:04d}/'
        zname=f'spZbest-{p:04d}-{m}.fits'
        zfile=get([pref+'v5_13_2/'+zname,pref+zname])
        pfile=get([pref+f'spPlate-{p:04d}-{m}.fits'])
        if os.path.isfile('reduce.py'):
            from reduce import reduce_plate
            reduce_plate(typ,i,p,pfile,zfile)
        else:
            print(fits.getdata(zfile,1).names, fits.getheader(pfile,0)['COEFF0'])
            break
