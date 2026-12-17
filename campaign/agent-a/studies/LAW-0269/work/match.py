from launch import *
from scipy.signal import resample
import concurrent.futures
root=Path(os.environ['TMPDIR'])/'wt269'
def first():
    evolve('join',32,40,12,268,'fall3',1440,1440,.5)
def bridge(n,mul):
    src=np.fromfile(root/'join').reshape(4,32,32,32)
    a=src.copy()
    if n!=32:
        for j in [1,2,3]:a=resample(a,n,axis=j)
    f=root/('match%d_%d'%(n,mul))
    a.tofile(f)
    r=subprocess.check_output(['./fields',str(n),'40',str(mul),'800',str(f),str(800*mul),str(800*mul)])
    d=np.loadtxt(r.splitlines()).T
    t,K,D,V,A,B=d[:6];E=K+D+V;t+=1440
    w=(K-D/3-V)/E;F=(A+B)/E
    onset=t[np.argmax(D>.01*E)] if np.any(D>.01*E) else -1
    def mean(x,lo):
        ok=(t>=lo)&(t<=lo+80)
        return np.trapezoid(x[ok],t[ok])/80 if t[-1]>=lo+80 and onset>0 else -1.
    return [n,mul,E[0],max(abs(E/E[0]-1)),onset,mean(w,2160),mean(F,2160),mean(w,onset+160),mean(F,onset+160),max(abs(d[8]))]
if __name__=='__main__':
    first()
    with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.getenv('MATCH_JOBS',2))) as ex:
        data=list(ex.map(lambda p:bridge(*p),[(48,12),(56,16),(40,12),(32,12),(32,24)]))
    np.savetxt('match.log',data,fmt='%.9g',header='N mul Ejoin drift onset w2160 ang2160 w160 ang160 J')
