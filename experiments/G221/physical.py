"""Explicit independent lane processes, physical dock handshakes, spinors and thermal transitions."""
import cmath,math,sys
import numpy as np
from shared import *
R={"emitP":.58,"emitS":.43,"grantPlus":.69,"grantMinus":.31,"eff":.82}
TEMP=1.; GAP=1.; RELAX=.76
R["up"]=RELAX/(1+math.exp(GAP/TEMP));R["down"]=RELAX-R["up"]
AR=.11; AK=.24; BR=.22; BK=.48; TH=.48
N=2**19

def fresh():
    return [1+0j,1/math.sqrt(2)+0j,1/math.sqrt(2)+0j,0]

def update_material(m,impulse,world):
    a,l,h,run=m
    strong=impulse!=0; run=run+1 if strong else 0
    a*=cmath.exp(1j*(AR+AK*strong))
    angle=BR+BK*strong
    l*=cmath.exp(-.5j*angle);h*=cmath.exp(.5j*angle)
    if run>=2 and world!="cold_only":
        theta=TH*(1 if impulse>0 else -1)*(-1 if world=="third" and run>=3 else 1)
        c=math.cos(theta/2); s=-1j*math.sin(theta/2)
        l,h=c*l+s*h,s*l+c*h
    return [a,l,h,run]

def decode(m):
    a,l,h,_=m
    b=2*l.conjugate()*h; z=abs(l)**2-abs(h)**2
    assert abs(abs(b)**2+z*z-1)<1e-11
    return a,b,z

def short():
    rng=np.random.default_rng(53157)
    d={k:dict(hits=int(rng.binomial(N,r)),trials=N) for k,r in R.items()}
    c=fresh(); rest=update_material(c,0,"live"); single=update_material(c,2,"live")
    pair=update_material(single,-2,"live")
    for key,m in (("no_impulse",rest),("cold_strong",single),("two_strong",pair)):
        a,b,z=decode(m)
        d[key]=dict(rotor=[a.real,a.imag],ramsey=[b.real,b.imag],spin_work=z/2)
    d["workmeter"]=dict(spring=4,retained=3,heat=1,gap=GAP,kBT=TEMP,reset_gap=3,zeeman_gap=1)
    d["spatial"]=dict(first_contact=1,unbiased_two_port_probability=.5)
    write_json("short-records.json",d)

def probes(n,t,active):
    edges={tuple(sorted((j,(j+1)%n))) for j in range(n)}|{(t,n)}
    if active:edges.add((0,t))
    adj=[set() for _ in range(n+1)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    seen={0};dist=0
    while t not in seen:
        seen|=set().union(*(adj[j] for j in seen));dist+=1
    def hit(i,dest):
        ix=[j for j in range(n+1) if j!=dest]
        transition=np.eye(n+1)
        for j in ix:
            for q in adj[j]:transition[j,q]-=1/len(adj[j])
        return float(np.linalg.solve(transition[np.ix_(ix,ix)],np.ones(n))[ix.index(i)])
    return (dist,hit(0,t),hit(t,0)),sorted(edges)

def launch(c,lane,ports,active):
    p=c["p"];coin=c["emitter"]
    route=ports[lane][int((p>0)^coin)]
    c["emitter"]=not coin
    c["path"]=[4] if active and lane==0 and len(route)>1 else list(route)
    c["index"]=0

def micro(route,world,seeds,grants,prefer,geometry):
    n,t,ports,prep=ROUTES[route]
    carriers=[dict(p=p,store=list(s),emitter=bool(coin),m=fresh()) for p,s,coin in zip((1,-1),prep,seeds)]
    for i,c in enumerate(carriers):launch(c,i,ports,False)
    home=-1; latch=False;first=1 if world=="reversed" else 0; addressed=first
    trace=[]; order=[];weight=1.;present=fresh()
    for k in range(HORIZON):
        # The local receiver needs only its addressed dock. Other enabled local
        # moves may execute until that dock becomes ready; a parked token stays put.
        while carriers[addressed]["index"]<len(carriers[addressed]["path"]):
            i=next(j for j in (prefer,1-prefer) if carriers[j]["index"]<len(carriers[j]["path"]))
            c=carriers[i];site=c["path"][c["index"]];c["index"]+=1
            p=c["p"];q=c["store"][site]
            c["p"],c["store"][site]=q,p
            if i==0:c["m"]=update_material(c["m"],q-p,world)
            order.append(str(i))
        c=carriers[addressed]; p=c["p"];before=home
        c["p"],home=home,p
        assert c["p"]+home==p+before and c["p"]**2+home**2==p*p+before*before
        if addressed==0:
            c["m"]=update_material(c["m"],before-p,world)
            present=c["m"][:]
        latch=latch or before!=p
        a,b,z=decode(present)
        order.append("P" if addressed==0 else "S")
        trace.append((addressed,home,int(latch),a,b,z,geometry[int(latch and world!="isolated")]))
        launch(c,addressed,ports,latch and world!="isolated")
        if k==0:addressed=1-first
        elif k<HORIZON-1:
            addressed=grants[k-1]
            pp=R["grantPlus" if home==1 else "grantMinus"]
            weight*= pp if addressed==0 else 1-pp
    return trace,"".join(order),weight

def record(trace):
    p0,p1=1.,0.; armed=False; entries=0;out=[]
    for k,(who,home,latch,a,b,z,probe) in enumerate(trace,1):
        fired=0.;newarm=(not armed and who==0)
        if armed:
            fired=p1*(1-R["down"])
            p0,p1=p0*(1-R["up"])+p1*R["down"],p0*R["up"]
        if newarm:armed=True
        entries+=who==0
        timeout=(p0+p1) if k==HORIZON else 0.
        stop=fired+timeout
        h=fired*R["eff"]*(who==0)
        by=fired*R["eff"]*(who==1)
        ret=[h,by,fired-h-by,timeout,h*a.real,h*a.imag,h*b.real,h*b.imag,h*z]
        for v in (a.conjugate()*b,a.conjugate()**2*b):ret.extend((h*v.real,h*v.imag))
        ret.extend((stop*entries,stop*entries-h,stop*(entries>0)-h,stop*armed,fired,
                    fired+(p1 if k==HORIZON else 0),stop*z/2,4*latch*stop,3*latch*stop,latch*stop))
        ret.extend(stop*v for v in probe);out.append(ret)
    return np.array(out)

def held():
    rows=[]; sched=[]; edges=[]; thermal=[]
    for world in WORLDS:
        for route,(n,t,_,_) in ROUTES.items():
            geom=[]
            for flag in (0,1):
                x,ee=probes(n,t,flag and world!="isolated");geom.append(x)
                for a,b in ee:edges.append(dict(world=world,route=route,latch=flag,a=a,b=b,home=0,target=t,
                                              rod=x[0],out_hits=x[1],back_hits=x[2]))
            aggregate=np.zeros((HORIZON,len(FIELDS)))
            for seed in range(4):
                seeds=digits(seed,2)
                seedw=math.prod(R[prob] if s else 1-R[prob] for s,prob in zip(seeds,("emitP","emitS")))
                for gi in range(2**(HORIZON-2)):
                    grants=digits(gi,HORIZON-2)
                    trace,ordp,w=micro(route,world,seeds,grants,0,geom)
                    other,ords,w2=micro(route,world,seeds,grants,1,geom)
                    assert trace==other and w==w2
                    rec=record(trace)
                    assert abs(rec[:,:4].sum()-1)<1e-12
                    aggregate+=seedw*w*rec
                    a,b,z=trace[-1][3:6]
                    sched.append(dict(world=world,route=route,seeds=seed,grant_word=gi,weight=seedw*w,
                        home_symbols="".join("PS"[r[0]] for r in trace),home_momenta="".join("+" if r[1]>0 else "-" for r in trace),
                        primary_first_events=ordp,secondary_first_events=ords,observed_receiver_trace_equal=int(trace==other),
                        last_accepted_ax=a.real,last_accepted_ay=a.imag,last_accepted_bx=b.real,last_accepted_by=b.imag,last_accepted_bz=z))
            assert abs(aggregate[:,:4].sum()-1)<1e-11
            occupied=aggregate[:,FIELDS.index("one")].sum()
            gap_high=3.; beta=1/TEMP
            down=RELAX/(1+math.exp(-gap_high*beta))
            up=down*math.exp(-gap_high*beta)
            trans=((1-up,up),(down,1-down))
            for i in (0,1):
                for j in (0,1):
                    mass=(occupied if i else 1-occupied)*trans[i][j]
                    work=i*(gap_high-GAP)+j*(GAP-gap_high)
                    heat=gap_high*(i-j)
                    thermal.append(dict(world=world,route=route,initial=i,final=j,mass=float(mass),
                            forward=float(trans[i][j]),reverse=float(trans[j][i]),work=float(work),heat=float(heat),
                            delta=float(GAP*(j-i))))
            for k,v in enumerate(aggregate,1):rows.append(dict(world=world,route=route,receipt=k,**dict(zip(FIELDS,map(float,v)))))
    table("thermal-events.csv",thermal);table("raw.csv",rows);table("causal-traces.csv",sched);table("marker-contacts.csv",edges)

if __name__=="__main__":{"short":short,"held":held}[sys.argv[1]]()
