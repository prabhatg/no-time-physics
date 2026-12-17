from launch import *
from spectrum import measure
root=Path(os.environ['TMPDIR'])/'wt269'
# Window centered on the first breakup record of the wider 268 run
def wave(n,mul,L,start,end):
    name='gw%d_%d'%(n,mul)+('sync' if start!=2080 else '')
    evolve(name,n,L,mul,268,'fall3',end,start,1.)
    y=np.memmap(root/name,mode='r',dtype='float64').reshape(-1,4,n,n,n)
    raw=np.loadtxt(root/(name+'.raw')).T
    t,K,D,V=raw[:4];e=K+D+V
    measure(y,L,raw,start,1.,name)
    for ext in ['masks','slice']:Path(name+'.'+ext).unlink()
    onset=t[D>.01*e]
    out=[n,mul,L,onset[0] if len(onset) else -1,max(abs(e/e[0]-1))]
    for lo,hi,num,p,q,r in [np.loadtxt(name+'.gw').T]:
        for power in (p,q,r):
            j=power.argmax()
            out.extend([num[j],267.33*np.sqrt(lo[j]*hi[j]),power[j]*1.606e-5/.25,power[(lo>.28650)&(hi<1.28403)].sum()*1.606e-5])
    np.savetxt(name+'.log',[out],fmt='%.7g',header='n mul L onset drift (modeCount MHz peakOmega bandOmega)x3')
    (root/name).unlink()
if __name__=='__main__':
    start=1820 if len(sys.argv)>3 else 2080
    wave(int(sys.argv[1]),int(sys.argv[2]),56,start,start+480)
