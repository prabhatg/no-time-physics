"""Mean controller energy added to the shells, without shifting the calibrated actions."""
import transfer as t
from transfer import *
import radial
from multiprocessing import Pool
def geometry(c,n):
    count=np.array([4,n])
    a,b=(count-4)*basegap+stock
    m=add(4,0,A+a)
    u=10*(root(10,.95)-root(10,1.3))+b
    M=add(10,m,u)
    alpha=1-u/(10*root(10,m))
    D=alpha/(2*(6+2*m*log((10-2*m)/(4-2*m))))
    return count,D,np.array([alpha*root(4,m),root(10,M)]),M
def schedule(c,n):
    count,D,N,M=geometry(c,n)
    hold=round(32*geometry(c,4)[2][1]*c.delay)/32
    start=np.array([c.ret,hold/N[1]])
    end=start+np.round(lapse*T*256)/(256*N)
    finish=end+7.65*lapse/N
    return start,end,finish,7/(16*D),hold
if __name__=='__main__':
    with Pool(4) as pool:
        rows=pool.map(radial.evolve,[(2048,s,b) for s in (0,1) for b in (True,False)])
    f,w=table('refined','L sender weak energy ADM initialCentroid initialFlux t tauA tauB drift')
    for r in rows:w(r)
    f.close()
    t.geom=geometry;t.clock=schedule
    f,w=table('mass','L storeA storeB ADM travel marginMin waveReturn residual S')
    for L in [0,16,32,64,128,256,512]:
        stock=pi*L*h/2*(1/4+1/(7.5*lapse))
        _,D,N,M=geometry(Setup(),4)
        c=Setup(length=.5/D/L0)
        if L==0: assert abs(c.delay-L0)<1e-10
        t.channel.cache_clear()
        val=trial(c,'local',0,128)
        margins=[]
        for n in range(1,5):
            start,end,finish,front,hold=schedule(c,n)
            margins.append(front+min(end)-max(finish))
        w([L,*stock,M,c.delay,min(margins),val[21],val[19],val[4]])
    f.close()
