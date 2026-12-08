"""Direct piecewise-ballistic motion of mobile carriers, momentum balance, piston, material phases."""
import cmath,math,sys,itertools
import numpy as np
from shared import *
APR=.071;BPR=.142;BWAIT=.037;KICK=.117;TILT=.20;EFF=.81
RATES=(.47,.61,.53,.39,.56);N=2**19

def spinz(s,ang):
    l,h=s
    return l*cmath.exp(-.5j*ang),h*cmath.exp(.5j*ang)
def spinx(s,ang):
    l,h=s;c=math.cos(ang/2);b=-1j*math.sin(ang/2)
    return l*c+h*b,l*b+h*c
def bloch(s):
    l,h=s
    return 2*l.conjugate()*h,abs(l)**2-abs(h)**2
def readstate(a,s):
    z,h=bloch(s)
    return dict(rotor=[a.real,a.imag],ramsey=[z.real,z.imag],zeeman_work=h/2)
def short():
    rng=np.random.default_rng(570167);v={}
    for key,r in zip([f"launch{j}" for j in range(5)]+["eff"],[*RATES,EFF]):
        v[key]=dict(trials=N,hits=int(rng.binomial(N,r)))
    sp=(1/math.sqrt(2),1/math.sqrt(2));a=cmath.exp(1j*APR)
    v["free"]=readstate(a,spinz(sp,BPR));v["wait"]=readstate(a,spinz(sp,BPR+BWAIT))
    # A +2 impulse following a quarter-turn analyzing preparation calibrates the transverse torque.
    s=spinz(sp,math.pi/2);s=spinx(spinz(s,4*KICK),2*TILT)
    v["impulse"]=readstate(cmath.exp(2j*KICK),s)
    v["spring"]=dict(impulse_to_first_release=2,work_quanta=1,bond_retained=.75,heat=.25)
    v["bath"]=dict(sites=BATH,excitations=EXC,bit_gap=1)
    v["calibrants"]=dict(rod=1,spring_extension_at_unit_force=1,bridge_extension_at_unit_force=2,
                         pressure_gain=3,preload_magnitude=1,mass=1,piston_length=6)
    writejson("short-records.json",v)

def geometry(n,t,connected):
    es=[(i,(i+1)%n,1.) for i in range(n)]
    if connected:es.append((0,t,.5))
    reach={0};steps=0
    while t not in reach:
        front={b for a,b,k in es if a in reach}|{a for a,b,k in es if b in reach}
        reach|=front;steps+=1
    K=np.zeros((n,n))
    for a,b,k in es:
        K[a,a]+=k;K[b,b]+=k;K[a,b]-=k;K[b,a]-=k
    free=[i for i in range(n) if i!=t];force=np.zeros(n);force[0]=1
    pos=np.zeros(n);pos[free]=np.linalg.solve(K[np.ix_(free,free)],force[free])
    return (steps,float(pos[0])),[(a,b,k,float(pos[a]-pos[b])) for a,b,k in es]

def integrate(route,world,seed,reverse,geom):
    n,t,lengths,stores=ROUTES[route];ps,polar,home=pose(seed)
    stores=[list(s) for s in stores];ph=1+0j;sp=(1/math.sqrt(2),1/math.sqrt(2))
    pockets=[{},{}];teeth=0;ratchet=0;sub=0;gate=0;wait=0.;both_wait=0.;dual=0;entries=0
    cutoff=(2,6,10,14) if world=="coarse" else (2,5,8,11)
    def depart(j,p):
        ix=int((p>0)^bool(polar[j]));polar[j]^=1
        if j==0 and teeth>=2 and world!="jammed":ix=2
        pockets[j]=dict(site=ix,leg=0,p=p,remain=lengths[j][ix][0],land=-1)
    def kick(delta):
        nonlocal ph,sp
        ph*=cmath.exp(1j*KICK*abs(delta))
        sp=spinx(spinz(sp,2*KICK*abs(delta)),delta*TILT)
    for j in (0,1):depart(j,ps[j])
    trace=[]
    while len(trace)<NGRANT:
        sub+=1
        if sub>1000:raise RuntimeError("No new contacts")
        ready=[q["leg"]==2 for q in pockets]
        parked=ready[0];jam=all(ready)
        if parked: wait+=.5
        if jam:both_wait+=.5
        ph*=cmath.exp(.5j*APR*(not(parked and world=="silent")))
        omega=BPR*(not(parked and world=="silent"))+BWAIT*parked*(world!="silent")+.09*jam*(world=="crowded")
        sp=spinz(sp,.5*omega)
        gate=max(0,gate-.5)
        for j in ((1,0) if reverse else (0,1)):
            q=pockets[j]
            if q["leg"]==2:continue
            q["remain"]-=abs(q["p"])*.5
            if q["remain"]!=0:continue
            if q["leg"]==0:
                site=q["site"];old=q["p"];q["p"],stores[j][site]=stores[j][site],old
                if j==0:kick(q["p"]-old)
                q["leg"]=1;q["remain"]=lengths[j][site][1]
            else:
                q["leg"]=2;q["land"]=sub/2
        ready=[i for i in (0,1) if pockets[i]["leg"]==2]
        if gate or not ready:continue
        if len(ready)==1:j=ready[0]
        else:
            dual+=1
            force=3*(abs(pockets[0]["p"])-abs(pockets[1]["p"]))+(1 if home>0 else -1)
            j=int(force<0)
            if world=="fifo" and pockets[0]["land"]!=pockets[1]["land"]:j=min(ready,key=lambda i:pockets[i]["land"])
        p=pockets[j]["p"];d=home-p;oldhome=home;home=p
        assert p*p+oldhome*oldhome==home*home+(p+d)**2
        if j==0:entries+=1;kick(d)
        ratchet+=abs(d);oldteeth=teeth;teeth=sum(v<=ratchet for v in cutoff)
        z,bz=bloch(sp);a=ph
        trace.append(dict(clock=sub/2,who=j,p=p,prior=oldhome,delta=d,force=(3*(abs(pockets[0]["p"])-abs(pockets[1]["p"]))+(1 if oldhome>0 else -1)) if len(ready)==2 else 0,
             landP=pockets[0]["land"],landS=pockets[1]["land"],qP=pockets[0]["p"],qS=pockets[1]["p"],
             wait=wait,both=both_wait,dual=dual,rain=ratchet,teeth=teeth,packet=teeth-oldteeth,
             a=a,b=z,z=bz,entries=entries,geo=geom[int(teeth>=2 and world!="jammed")]))
        # Live piston traverses a six-unit stroke with the velocity of the captured momentum store.
        gate=6/abs(home)
        depart(j,oldhome)
    return trace

def collect(trace):
    # Exact physical uniform reservoir microstates and exact random choice of one of six bath sites.
    micro={};combs=list(itertools.combinations(range(BATH),EXC))
    for c in combs:micro[sum(1<<i for i in c)]=1/len(combs) # bit state is mask bit BATH
    armed=False;rows=[];reset={}
    for k,e in enumerate(trace,1):
        j=e["who"];fire=0.;fired_states={}
        if armed:
            nxt={}
            for mask,mass in micro.items():
                b=(mask>>BATH)&1
                for site in range(BATH):
                    q=(mask>>site)&1
                    new=mask if b==q else mask^(1<<BATH)^(1<<site)
                    dest=fired_states if b==q==1 else nxt
                    dest[new]=dest.get(new,0.)+mass/BATH
            micro=nxt;fire=sum(fired_states.values())
        armed|=(j==0)
        stopped=fired_states.copy()
        if k==NGRANT:
            for mask,mass in micro.items():stopped[mask]=stopped.get(mask,0.)+mass
        for mask,mass in stopped.items():reset[mask]=reset.get(mask,0.)+mass
        tot=sum(stopped.values());tout=tot-fire;one=sum(v for mask,v in stopped.items() if mask&(1<<BATH))
        h=fire*EFF*(j==0);s=fire*EFF*(j==1);a=e["a"];b=e["b"]
        vals=[h,s,fire-h-s,tout,h*a.real,h*a.imag,h*b.real,h*b.imag,h*e["z"]]
        for val in (a.conjugate()*b,a.conjugate()**2*b):vals.extend((h*val.real,h*val.imag))
        vals.extend((tot*e["entries"],tot*e["entries"]-h,tot*(e["entries"]>0)-h,tot*armed,fire,one,
             tot*e["wait"],tot*e["both"],tot*e["z"]/2,tot*e["rain"],tot*e["teeth"],tot*e["teeth"],tot*.75*e["teeth"],
             tot*.25*e["teeth"],tot*e["dual"],tot*e["geo"][0],tot*e["geo"][1]))
        rows.append(vals)
    pair=np.zeros((2,2))
    for mask,mass in reset.items():
        i=(mask>>BATH)&1
        for s in range(BATH):pair[i,(mask>>s)&1]+=mass/BATH
    return np.array(rows),pair

def held():
    out=[];raw=[];profile=[];thermal=[];coords=[]
    for w in WORLDS:
        for r,(n,t,_,_) in ROUTES.items():
            geom=[]
            for fl in (0,1):
                v,es=geometry(n,t,fl and w!="jammed");geom.append(v)
                for a,b,k,dx in es:coords.append(dict(world=w,route=r,active=fl,a=a,b=b,stiffness=k,extension=dx,rod=v[0]))
            sums=np.zeros((NGRANT,len(FIELDS)));rr=np.zeros((2,2))
            for seed in range(32):
                tr=integrate(r,w,seed,False,geom)
                assert tr==integrate(r,w,seed,True,geom)
                weight=math.prod(p if b else 1-p for p,b in zip(RATES,seed_bits(seed)))
                rows,pair=collect(tr);sums+=weight*rows;rr+=weight*pair
                survive=1.
                for k,e in enumerate(tr,1):
                    prefix=dict(world=w,route=r,seed=seed,weight=weight,grant=k)
                    raw.append(dict(**prefix,**{k:v for k,v in e.items() if k not in ("a","b","geo")},
                                ax=e["a"].real,ay=e["a"].imag,bx=e["b"].real,by=e["b"].imag))
                    profile.append(dict(**prefix,local_elapsed=e["clock"],quanta=e["packet"],
                                    mass_at_grant=survive*weight,expected_release=weight*survive*e["packet"]))
                    survive-=sum(rows[k-1,:4])
            assert abs(sums[:,:4].sum()-1)<1e-10
            for k,row in enumerate(sums,1):out.append(dict(world=w,route=r,receipt=k,**dict(zip(FIELDS,map(float,row)))))
            for i,j in itertools.product(range(2),repeat=2):thermal.append(dict(world=w,route=r,i=i,j=j,mass=float(rr[i,j]),heat=i-j))
    table("raw.csv",out);table("grants.csv",raw);table("source-profile.csv",profile);table("reservoir.csv",thermal);table("elastic-contacts.csv",coords)

if __name__=="__main__":{"short":short,"held":held}[sys.argv[1]]()
