"""Obtain DESI DR1 and reduce primary units. Offline replay uses only aggregate data."""
import numpy as np, os, subprocess, hashlib
from astropy.io import fits
from reduce import tabular
roots=['https://data.desi.lbl.gov/public/dr1','https://webdav-hdfs.pic.es/data/public/DESI/DR1']
def get(p,program,kind):
    tail=f'spectro/redux/iron/healpix/main/{program}/{p//100}/{p}/{kind}-main-{program}-{p}.fits'
    dest='/tmp/'+tail.split('/')[-1]
    for root in roots:
        if subprocess.call(['curl','-sSfL','--connect-timeout','10','--max-time','120',root+'/'+tail,'-o',dest])==0:
            with open(dest,'rb') as f:
                print('SOURCE',tail,hashlib.file_digest(f,'sha256').hexdigest(),flush=True)
            return dest
    raise IOError(tail)
def read(p,prog):
    t=get(p,prog,'redrock')
    z=fits.getdata(t,'REDSHIFTS')
    os.unlink(t)
    path=get(p,prog,'coadd')
    with fits.open(path) as hd:
        ids=hd['FIBERMAP'].data['TARGETID'].copy()
        assert np.array_equal(ids,z['TARGETID'])
        wave=hd['Z_WAVELENGTH'].data
        m=(wave>=8050)&(wave<=8400)
        y,iv,mask=[hd['Z_'+key].data[:,m].astype(float) for key in ('FLUX','IVAR','MASK')]
        w=wave[m].copy()
    os.unlink(path)
    return w,y,iv,mask,ids,list(zip(z['SPECTYPE'],z['ZWARN'],z['Z']))
for i in range(12):
    p=23040+i
    try: both=[read(p,q) for q in ['bright','dark']]
    except IOError as e:
        print('missing',e,flush=True)
        if i==1 and not os.path.exists('/tmp/first515'):break
        continue
    open('/tmp/first515','w').close()
    assert np.array_equal(both[0][0],both[1][0])
    y,iv,mask,ids=[np.concatenate([v[k] for v in both]) for k in range(1,5)]
    tab=[dict(CLASS=c,ZWARNING=z,Z=r,FIBERID=j+1) for j,(c,z,r) in enumerate(both[0][-1]+both[1][-1])]
    galaxy=[id for id,row in zip(ids,tab) if row['CLASS'].strip()=='GALAXY' and not row['ZWARNING']]
    print('REPEAT',p,len(galaxy)-len(set(galaxy)))
    tabular('boss',i,p,both[0][0],y,iv,mask,tab)
