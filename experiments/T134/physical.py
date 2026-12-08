"""Held evaluator: enumerate explicit trajectories of two material clocks and locally addressed cells."""
from collections import defaultdict
from shared import *
DEVICE=dict(swap=.61,eff=.76,advance0=.67,advance1=.55)
ALPHA=.161
BETA=.073
def short():
    rng=np.random.Generator(np.random.PCG64(431329))
    records={}
    for tag,prob in DEVICE.items():
        n=131072
        records[tag]=dict(hits=int(rng.binomial(n,prob)),attempts=n)
    for tag,imp in [('rest',0),('unit_kick',1)]:
        a=ALPHA+BETA*imp
        records[tag]=dict(a_x=math.cos(a),a_y=math.sin(a),b_x=math.cos(2*a),b_y=math.sin(2*a))
    records['rod']=dict(modules=3,first_arrival=1)
    Path('short-records.json').write_text(json.dumps(records,sort_keys=True,indent=2)+'\n')
def sensor():
    s0,s1=1.,0.;rows=[(0.,s0,s1)]
    for _ in range(N):
        absorption=s1*DEVICE['advance1']
        v=s0*DEVICE['advance0'];s0-=v;s1+=v-absorption
        rows.append((absorption,s0,s1))
    return rows
def connections(n,latch,chord):
    edges={tuple(sorted([i,(i+1)%n])) for i in range(n)}
    if chord and latch:edges.add((0,n//2))
    return sorted(edges)
def rod(edges,tag):
    neighbors=defaultdict(set)
    for a,b in edges:neighbors[a].add(b);neighbors[b].add(a)
    seen={0};front={0};sweep=[(0,1,tag==0)]
    while tag not in seen:
        front=set().union(*(neighbors[q] for q in front))-seen
        if not front:raise ValueError('unreached rod target')
        seen|=front;sweep.append((len(sweep),len(seen),tag in seen))
    return len(sweep)-1,sweep
def evolve(n,case):
    # Addresses are manufactured ports. No continuous x or t appears in this transition.
    ports=[{d:(j+d)%n for d in (-2,-1,1,2)} for j in range(n)]
    initial=init_gates(n)
    sums=[defaultdict(lambda:np.zeros(len(COMP),complex)) for _ in range(N)]
    # Complex rotor; B uses two amplitudes with sigma-z level splitting.
    def visit(t,i,p,store,mass,rotor,lo,hi,first,visits,latch,draw,depos,restore,strong):
        g=store[i]
        for exchange,wt in ((0,1-DEVICE['swap']),(1,DEVICE['swap'])):
            newstore=list(store)
            if exchange:p2,newstore[i]=g,p
            else:p2=p
            assert p+g==p2+newstore[i] and p*p+g*g==p2*p2+newstore[i]**2
            bath=0.
            if case=='replenished':
                bath=(initial[i]**2-newstore[i]**2)/2
                newstore[i]=initial[i]
            E=(p2*p2-p*p)/2;dp=abs(p2-p)
            u=ALPHA+BETA*dp
            a2=complex(rotor.real*math.cos(u)-rotor.imag*math.sin(u),rotor.real*math.sin(u)+rotor.imag*math.cos(u))
            half=u+(.22 if case=='shift' and dp>=3 else 0.)
            psi0=lo*complex(math.cos(half),-math.sin(half));psi1=hi*complex(math.cos(half),math.sin(half))
            b2=2*psi0.conjugate()*psi1
            rr=ports[i][p2];pad=('H' if rr==0 else 'B' if rr==n//2 else 'D')
            now=t if first<0 and pad=='H' else first
            h=visits+int(pad=='H')
            on=int(latch or (i==0 and dp>=3))
            deb=draw+max(E,0.);rec=depos+max(-E,0.)
            restore2=restore+bath;hard=strong+int(dp>=3)
            assert abs((sum(x*x-y*y for x,y in zip(newstore,initial))+p2*p2-4)/2-restore2)<1e-10
            prob=mass*wt
            values=[1,a2,b2,a2.conjugate()*b2,a2.conjugate()**2*b2,h,float(now>0),on,deb,rec,(p2*p2-4)/2,restore2,hard]
            sums[t-1][now,pad,on]+=prob*np.array(values,complex)
            if t<N:visit(t+1,rr,p2,tuple(newstore),prob,a2,psi0,psi1,now,h,on,deb,rec,restore2,hard)
    visit(1,1,2,initial,1.,1+0j,1/math.sqrt(2),1/math.sqrt(2),-1,0,0,0.,0.,0.,0)
    return sums
def run():
    id=Path('id.txt').read_text().strip();rows=[];bonds=[];frontiers=[];launch=[]
    for case in setup(id)[0]:
        for route,n in ROUTES.items():
            spans=[]
            for on in (0,1):
                edges=connections(n,on,case=='braced')
                spansize,sweep=rod(edges,n//2);spans.append(spansize)
                for a,b in edges:bonds.append(dict(route=route,world=case,latch=on,a=a,b=b))
                for rnd,count,seen in sweep:frontiers.append(dict(route=route,world=case,latch=on,frontier_round=rnd,reached_count=count,target_seen=int(seen)))
            rec=evolve(n,case)
            for t,sums in enumerate(rec,1):
                for (first,pad,latch),v in sorted(sums.items()):
                    launch.append(dict(world=case,route=route,bin=t,first=first,pad=pad,latch=latch,mass=v[0].real,visits=v[5].real,kinetic_delta=v[10].real))
            rows+=readout(rec,route,case,DEVICE,sensor(),spans)
    dump('raw-outputs.csv',rows);dump('contact-records.csv.gz',launch)
    if id=='G197':dump('rod-bonds.csv',bonds);dump('rod-sweeps.csv',frontiers)
if __name__=='__main__':
    import sys
    if sys.argv[1]=='short':short()
    elif sys.argv[1]=='held':run()
