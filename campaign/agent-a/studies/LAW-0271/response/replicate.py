from projection import *
from concurrent.futures import ThreadPoolExecutor
def sample(tag):
    L,seed={'newseed':(32,269),'volume':(40,268)}[tag]
    n=40
    fn=root/tag
    initial(n,L,seed,.9,'both').tofile(fn)
    with open(root/(tag+'.raw'),'w') as out:
        subprocess.run(['./fields','40',str(L),'12','4800',str(fn),str(320*12),str(640*12)],stdout=out,check=True)
    loga=np.loadtxt(root/(tag+'.raw'))[:,-1]
    data=np.memmap(fn,mode='r',dtype='float64').reshape(-1,4,n,n,n)
    assert len(data)==14
    rows=[]
    for i,y in enumerate(data):
        t=640+320*i
        (E,fa,uv,*_),k,a,r=measure(y,n,L,loga[t*4])
        r[0]+=a[0];a[0]=0
        J=np.sum(r/np.hypot(1,k))/E
        b=a[1:]/k[1:]/E
        rows.append([t,E,uv,J,b.sum(),r.sum()/E,*[b[k[1:]<x].sum() for x in [.20,.25,.3,.375]],k[1]])
    np.savetxt(tag+'.rep',rows,fmt='%.12g',header='s energy UV J Y Er N20 N25 N30 N375 kmin')
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=int(os.getenv('LAW_JOBS',2))) as pool:
        list(pool.map(sample,['newseed','volume']))
