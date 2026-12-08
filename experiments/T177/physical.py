"""Independent Newtonian evaluator and quantized, on-board mechanical pickups."""
import cmath,sys
import numpy as np
from shared import *
K=3.; OMEGA=.29;A=.183;B=.366;G=.219;RECOIL=.091;RATES=(.53,.42,.61,.37);EFF=.81
def spin(s,axis,rads):
    u,v=s;x,y,z=axis;c=math.cos(rads/2);g=-1j*math.sin(rads/2)
    return (c*u+g*(z*u+(x-1j*y)*v),c*v+g*((x+1j*y)*u-z*v))
def vector(s):
    u,v=s; b=2*u.conjugate()*v
    return (b.real,b.imag,abs(u)**2-abs(v)**2)
def basis(kind,reverse=False,third=False):
    transverse=G*(1.20 if third else 1)
    x,y=(transverse,0) if kind=="out" else (0,transverse) if kind=="back" else (0,0)
    if reverse:x,y=y,x
    w=math.sqrt(x*x+y*y+B*B)
    return (x/w,y/w,B/w),w
def short():
    rng=np.random.default_rng(61177);o={}
    for i,q in enumerate((*RATES,EFF)):o["q"+str(i)]={"hits":int(rng.binomial(2**19,q)),"trials":2**19}
    d=.5*math.sqrt(1/K);dur=1.
    o["short_flight"]=dict(mass=1,compression_rod=1,length_rod=.5,ref=[math.cos(OMEGA*d),math.sin(OMEGA*d)])
    o["free"]=dict(ref=[math.cos(OMEGA*dur),math.sin(OMEGA*dur)],rotor=[math.cos(A*dur),math.sin(A*dur)],spin=[math.cos(B*dur),math.sin(B*dur)])
    o["field"]=dict(reference_advance=OMEGA*dur,transverse_alone=[math.cos(G*dur),math.sin(G*dur)])
    o["impact"]=dict(signed_momentum=1,rotor_kick=RECOIL,spin_kick=-RECOIL/2)
    o["rod"]=dict(pitches=4.,reference_mark_separation=4.)
    writej("short-records.json",o)
def meters(n,t,active,k):
    es=[(i,(i+1)%n,k) for i in range(n)]
    if active:es.append((0,t,k/2))
    seen={0};rod=0
    while t not in seen:
        seen|={j for i,j,_ in es if i in seen}|{i for i,j,_ in es if j in seen};rod+=1
    mat=np.zeros((n,n))
    for i,j,k0 in es:mat[i,i]+=k0;mat[j,j]+=k0;mat[i,j]-=k0;mat[j,i]-=k0
    free=[i for i in range(n) if i!=t];b=np.zeros(n);b[0]=1
    d=np.linalg.solve(mat[np.ix_(free,free)],b[free])
    return rod,float(d[0])
def thermal(last,first):
    # Two-step finite counter with independent calibrated reference efficiencies fixed by build.
    left,mid=1.,0.;fire=0.
    for i in range(max(0,last-first)):
        fire=mid*.62;left,mid=left*.3,left*.7+mid*.38
    return fire,(left+mid if last==H else 0),mid
def specimen(route,mat,w,seed,swapseq=False):
    pkg=link();n,t,paths,stores=ROUTES[route];stores=[list(v) for v in stores]
    p,h,latch=init(seed);mass=MASS[mat];ph=1+0j;st=(2**-.5,2**-.5)
    ref=.19;disp=0.;total_work=0.;hold=0;travel=0;reads=0;contacts=0;first=0;events=[];out=[];pool=[];ref0=ref;switched=False
    weights=seed_weight(seed,RATES)
    def emit(kind,dt,dx=0.,j=-1,delta=0):
        nonlocal ref,ph,st,disp,reads,travel
        before=ref;da=OMEGA*dt;ref+=da
        unit=TAU/4096; start=int(round(before/unit))%4096;end=int(round(ref/unit))%4096
        ticks=[i%4 for i in range(math.floor(before/(TAU/4))+1,math.floor((ref+1e-12)/(TAU/4))+1)] if da>0 else []
        cnt=lambda x:int(round(511+25000*x))
        events.append(dict(kind=kind,begin=start,end=end,edges="".join(str(q) for q in ticks),
                           d0=cnt(disp),d1=cnt(disp+dx),who=j,impulse=delta))
        disp+=dx;travel+=abs(dx);reads+=len(ticks)+1
        if kind=="kick":
            ph*=cmath.exp(1j*RECOIL*abs(delta));st=spin(st,(1,0,0),-RECOIL*delta/2)
        else:
            ph*=cmath.exp(1j*A*dt);ax,rate=basis(kind,w=="reversed",w=="alloy" and mat=="C")
            st=spin(st,ax,rate*dt)
    for cycle in range(4):
        # Both released simultaneously. Remote stores live on disjoint channels.
        acts=[];outgoing=[]
        for j in ((1,0) if swapseq else (0,1)):
            ix=int((p[j]>0)^(cycle%2==1));L1,L2=paths[j][ix]
            q=stores[j][ix];stores[j][ix]=p[j]
            t1=L1/(abs(p[j])*math.sqrt(K));t2=t1+L2/(abs(q)*math.sqrt(K))
            acts.append((t1,0,j,q-p[j]));acts.append((t2,1,j,q))
        lands=[q for q in acts if q[1]==1]
        # Exact ties use a local signed preload pressure comparator at the home dock.
        rival=1 if h<0 else 0; acts.sort(key=lambda q:(round(q[0],11),q[1],q[2]!=rival))
        last=0.
        for tm,tag,j,new in acts:
            if tm>last+1e-12:emit("free",tm-last)
            last=tm
            if tag==0:
                if j==0:emit("kick",0,0,0,new)
            else:
                old=h;h=new;p[j]=old;delta=old-new
                if j==0:emit("kick",0,0,0,delta)
                if abs(delta)>=2:switched=True
                emit("grant",0,0,j,delta)
                k=len(out)+1;contacts+=j==0
                if j==0 and not first:first=k
                fire,timeout,mid=thermal(k,first) if first else (0.,1. if k==H else 0.,0.)
                hm=fire*EFF*(j==0);bp=fire*EFF*(j==1);stop=fire+timeout
                bx,by,bz=vector(st);b=complex(bx,by);rod,ext=meters(n,t,switched and w!="isolated",K)
                vals=[hm,bp,fire-hm-bp,timeout,hm*ph.real,hm*ph.imag,hm*bx,hm*by,hm*bz]
                for q in (ph.conjugate()*b,ph.conjugate()**2*b):vals.extend((hm*q.real,hm*q.imag))
                vals.extend((contacts*stop-hm,stop*(contacts>0)-hm,stop*hold,stop*(ref-ref0)/TAU,stop*travel,
                    stop*total_work,stop*.9*total_work,stop*.1*total_work,stop*rod,stop*ext,stop*reads))
                out.append(vals)
                pool.append(dict(grant=k,who=j,home_mass=hm,stop=stop,wrap_bit=int(hold>0),reads=reads,ax=ph.real,ay=ph.imag,bx=bx,by=by,bz=bz))
        if cycle==3:break
        compress=1+.25*(abs(h)-1); ell=(.5 if route=="cedar" else .75)*(1+.5*((cycle+int(p[0]>0))%2))
        work=.5*K*compress**2; total_work+=work
        # Physical measured transfer from moving spring to a piston of separately prepared mass.
        dt=ell/math.sqrt(2*work/mass)
        emit("out",dt,ell); slow=latch and (cycle in (0,2)) and w!="clear"
        if slow:hold+=1
        emit("park",TAU/OMEGA if slow else 0.,0.)
        emit("back",dt,-ell)
    return out,events,pool
def held():
    sums=[];ev=[];truth=[];bath=[]
    for w in WORLDS:
      for r in ROUTES:
       for m in MASS:
        agg=np.zeros((H,len(LABELS))); initial=np.zeros(2)
        for s in range(16):
            weights=seed_weight(s,RATES);d,e,z=specimen(r,m,w,s)
            other=specimen(r,m,w,s,True)
            assert e==other[1] and z==other[2]
            agg+=weights*np.array(d);sid=hashlib.sha256(f"{w}/{r}/{m}/{s}".encode()).hexdigest()[:16];key=dict(world=w,route=r,material=m,seed=s,sid=sid)
            for i,a in enumerate(e):
                if a["kind"] in ("out","back"):a["kind"]="slider"
                ev.append(dict(**key,event=i,**a))
            for a in z:
                truth.append(dict(**key,weight=weights,**a));initial[a["wrap_bit"]]+=weights*a["stop"]
        for bit in (0,1):
            for initial_hot in range(4):
                for site in range(4):
                    new=int(initial_hot==site)
                    bath.append(dict(world=w,route=r,material=m,bit=bit,initial_hot=initial_hot,selected=site,
                                     new=new,heat=bit-new,mass=float(initial[bit]/16)))
        assert abs(agg[:,:4].sum()-1)<1e-10
        for i,v in enumerate(agg,1):sums.append(dict(world=w,route=r,material=m,grant=i,**dict(zip(LABELS,map(float,v)))))
    table("blind-pickup.csv.gz",[{k:v for k,v in a.items() if k not in ("world","route","seed")} for a in ev]);table("bath.csv.gz",bath);table("raw.csv",sums);table("pickup.csv.gz",ev);table("reunions.csv.gz",truth)
if __name__=="__main__":{"short":short,"held":held}[sys.argv[1]]()
