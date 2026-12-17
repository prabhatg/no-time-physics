from run import *
from concurrent.futures import ThreadPoolExecutor
dest=Path(os.environ['OUT'])
dest.mkdir(exist_ok=True,parents=True)
def probe(spec):
    tag,key,start,k,rate,eps,rev,dump=spec
    n,L,mul,*_=cases['fine' if key=='late' else key if key!='vac' else 'base']
    f=dest/(tag+'.start')
    if key=='vac':
        z=np.zeros((4,n,n,n));z[0]=1.;z.tofile(f)
    else:
        t=start-(2400 if key=='late' else 480)
        mat=np.memmap(root/key,dtype='float64',mode='r').reshape(-1,4,n,n,n)
        mat[t//40].tofile(f)
        raw=np.loadtxt(root/(key+'.raw'))
        assert abs(raw[start*4 if key!='late' else t*4,0]-(start if key!='late' else t))<1e-8
        L*=np.exp(raw[start*4 if key!='late' else t*4,-1])
    args=[n,L,rate or mul,k,64,f,dest/(tag+'.snap') if dump else '-',eps,rev]
    with open(dest/(tag+'.trace'),'w') as out:
        subprocess.run(['./tangent',*map(str,args)],stdout=out,check=True)
    (dest/(tag+'.par')).write_text(f'{n} {L:.15g} {k}\n')
    f.unlink()
    print('done',tag,flush=True)
caseset=[]
for key,s,mode in [('vac',0,3),('base',640,3),('fine',640,3),('other',640,3),('larger',640,4),('fine',1600,3),('late',4800,3)]:
    for k in (0,mode):
        caseset.append((key+str(s)+'k'+str(k),key,s,k,0,0,0,int(k==0 and key not in ['vac','other'])))
for tag,m,e,r,d in [('half',24,0,0,1),('reverse',12,0,1,1),('plus',12,.00001,0,0),('minus',12,-.00001,0,0),('plus2',12,.000005,0,0),('minus2',12,-.000005,0,0)]:
    caseset.append((tag,'base',640,3,m,e,r,d))
caseset.append(("late4800k1","late",4800,1,0,0,0,0))
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=int(os.getenv('LAW_JOBS',4))) as pool:
        list(pool.map(probe,caseset))
