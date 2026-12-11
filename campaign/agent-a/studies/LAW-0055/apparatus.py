"""Forward simulation. Evolve each occupied local degree and resolve the output microstates."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import cmath,csv,math

@lru_cache(None)
def evolve(d,path,q):
    # basis amplitude of the cyclic mechanism and the compensating shift of its support
    state={(0,0):1+0j}
    supply=2*d
    for op in path:
        new=defaultdict(complex)
        for (s,t),amp in state.items():
            if op=='X':
                new[(s+q)%d,(t-q)%d]+=amp
            else:
                new[s,t]+=amp*cmath.exp(2j*math.pi*s*q/d)
        state=new
        supply-=1
    assert supply==0 and set(state)=={(0,0)}
    return state[0,0]

def preparation(mode,N,c):
    # Yield unnormalised independent pure components, with relative amplitudes.
    if mode=='private':
        yield [(i,1-i,j,1-j,1) for i,j in product(range(2),repeat=2)]
        return
    hands=[[(1,0,1),(0,1,c)]] if c else [[(1,0,1)],[(0,1,1)]]
    if mode=='independent':
        refs=[[(i,j,1)] for i,j in product(range(N+1),repeat=2)]
    elif mode=='diagonal':
        refs=[[(i,N-i,1)] for i in range(N+1)]
    else:
        refs=[[(i,N-i,(-1)**i if mode=='reverse' else 1) for i in range(N+1)]]
    for Q,R in product(hands,refs):
        yield [(a,k,b,l,h*r) for (a,b,h),(k,l,r) in product(Q,R)]

@lru_cache(None)
def read(q,n,N,axis,basis):
    k=q+n
    if k==0 or k>N:
        return [('L',q,n,1)]
    f=cmath.exp(-1j*(axis*math.pi/2+basis)*q)/math.sqrt(2)
    return [('p',0,k,f),('m',1,k-1,f*(-1)**q)]

def loss(sign,eff):
    return [('L',1)] if sign=='L' else [(sign,eff),('L',1-eff)]

def run(mode,N,c,v,a,b,x,y,gauge=(0.,0.),eta=(.9,.8)):
    out=defaultdict(float)
    norm=0
    for component in preparation(mode,N,c):
        amps=defaultdict(complex)
        for i,k,j,l,phase in component:
            norm+=abs(phase)**2
            amp=phase*evolve(2,a,i)*evolve(3,b,j)*cmath.exp(1j*(i*gauge[0]+j*gauge[1]))
            env=[(0,v),(1,math.sqrt(1-v*v))] if j else [(0,1)]
            for (u,r,t,F),(w,s,h,G),(mark,H) in product(read(i,k,N,x,gauge[0]),read(j,l,N,y,gauge[1]),env):
                assert r+t==i+k and s+h==j+l
                amps[u,w,r,t,s,h,mark]+=amp*F*G*H
        for (u,w,r,t,s,h,mark),am in amps.items():
            p=abs(am)**2
            for (U,e),(W,f) in product(loss(u,eta[0]),loss(w,eta[1])):
                out[U+W]+=e*f*p
            for key,value in zip(METERS,[u=='L',w=='L',(u!='L')*(1-eta[0]),(w!='L')*(1-eta[1]),
                                         r,t,s,h,mark,4,6,2]):
                out[key]+=value*p
    return [out[k]/norm for k in PORTS+METERS]

PORTS='pp pm mp mm pL mL Lp Lm LL'.split()
METERS='edgeA edgeB lossA lossB dumpA refA dumpB refB tag heatA heatB reset'.split()

def queues(x,z):
    if not x+z:
        yield ''
    if x:
        for t in queues(x-1,z):
            yield 'X'+t
    if z:
        for t in queues(x,z-1):
            yield 'Z'+t

def inputs():
    for a,b,v in product(queues(2,2),queues(3,3),[1,.6,0]):
        yield 'private',1,1,v,a,b
    for m,N,c,v in product(['joint','reverse','diagonal','independent'],[1,3,7],[1,-1,0],[1,.6,0]):
        for a,b in [('XXZZ','XXXZZZ'),('XXZZ','XZXXZZ'),('XZXZ','XXXZZZ'),('XZXZ','XZXXZZ'),('ZXXZ','ZXXZXZ')]:
            yield m,N,c,v,a,b

if __name__=='__main__':
    with open('observations.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('id mode N c v A B axisA axisB'.split()+PORTS+METERS)
        for i,args in enumerate(inputs()):
            for x,y in product(range(2),repeat=2):
                out=run(*args,x,y)
                writer.writerow([i,*args,x,y,*[round(z,14) for z in out]])
