"""Independent collision-time solver; no stepping mesh, enumeration of reservoir or evaluator input."""
from shared import *
import cmath
import numpy as np

def fit():
    co=readjson("short-records.json");f={k:v["hits"]/v["trials"] for k,v in co.items() if "trials" in v}
    ang=lambda key,m:cmath.phase(complex(*co[key][m]))
    f.update(ar=ang("free","rotor"),br=ang("free","ramsey"),dw=ang("wait","ramsey")-ang("free","ramsey"),
        kick=ang("impulse","rotor")/2,tilt=math.atan2(2*co["impulse"]["zeeman_work"],co["impulse"]["ramsey"][1])/2,
        **co["spring"],**co["calibrants"],**co["bath"])
    writejson("fit.json",f);return f

def thermo(p,B,M):
    end=(M-p)/B
    h=lambda u:-u*math.log(u)-(1-u)*math.log1p(-u)
    om0=math.comb(B,M);om1=math.comb(B,M-1)
    sj=lambda u:h(u)+(1-u)*math.log(om0)+u*math.log(om1)
    return dict(initial_one=p,final_one=end,heat_bath=p-end,work=0.,entropy_gain=sj(end)-sj(p),
       equilibrium_one=M/(B+1),ratio=om1/om0,erase_capacity_loss=math.log1p(om1/om0))

def predict(w,r,seed,f):
    n,t,L,sh=ROUTES[r];ps,flags,memory=pose(seed);sh=[list(q) for q in sh];legs=[None,None]
    released=0; totalimp=0; block=0.; now=0.;phase=0.;x=1.;y=z=0.;wait=overlap=0.;contention=0;entries=0;first=0
    def prep(j,d,p):
        b=int((p>0)^bool(flags[j]));flags[j]^=1
        if j==0 and released>=2 and w!="jammed":b=2
        outward,inward=L[j][b];q=sh[j][b];sh[j][b]=p
        turn=d+outward/abs(p);arrival=turn+inward/abs(q)
        legs[j]=(turn,arrival,q,q-p)
    def rz(angle):
        nonlocal x,y
        x,y=x*math.cos(angle)-y*math.sin(angle),x*math.sin(angle)+y*math.cos(angle)
    def kick(dp):
        nonlocal phase,y,z
        phase+=f["kick"]*abs(dp);rz(2*f["kick"]*abs(dp))
        a=f["tilt"]*dp;y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a)
    for j in (0,1):prep(j,0,ps[j])
    # Independent probability law for absorption following two successive one readings.
    B=f["sites"]; M=f["excitations"];up=M/B;down=(B-M+1)/B
    Q=np.array([[1-up,down],[up,0.]])
    surv=[np.linalg.matrix_power(Q,k)@np.array([1.,0.]) for k in range(NGRANT+1)]
    ret=[];profile=[];still=1.
    for k in range(1,NGRANT+1):
        turn,ap,_,rkick=legs[0];as_=legs[1][1];tnew=max(block,min(ap,as_))
        points=sorted({now,tnew}|{e for e in (turn,ap,as_) if now<e<tnew})
        for lo,hi in zip(points,points[1:]):
            mid=(lo+hi)/2;dt=hi-lo;parked=mid>=ap;crowd=parked and mid>=as_
            wait+=dt*parked;overlap+=dt*crowd;enabled=not(parked and w=="silent")
            phase+=f["ar"]*dt*enabled
            rz((f["br"]*enabled+f["dw"]*(parked and enabled)+.09*crowd*(w=="crowded"))*dt)
            if hi==turn:kick(rkick)
        ids=[j for j in (0,1) if legs[j][1]<=tnew]
        if len(ids)==2:
            contention+=1
            pressures=[f["pressure_gain"]*abs(legs[0][2])+math.copysign(f["preload_magnitude"],memory),f["pressure_gain"]*abs(legs[1][2])]
            j=max(ids,key=lambda g:pressures[g])
            if w=="fifo" and ap!=as_:j=int(as_<ap)
        else:j=ids[0]
        incoming=legs[j][2];dp=memory-incoming
        if j==0:
            kick(dp);entries+=1
            if not first:first=k
        old=released;totalimp+=abs(dp)
        first_tooth=f["impulse_to_first_release"]
        spacing=4 if w=="coarse" else 3
        released=sum(first_tooth+spacing*i<=totalimp for i in range(4))
        block=tnew+f["piston_length"]/abs(incoming);prep(j,tnew,memory);memory=incoming;now=tnew
        lag=k-first if first else 0
        fire=surv[lag-1][1]*(1-down) if lag>0 else 0.
        timed=sum(surv[lag]) if k==NGRANT else 0.;done=fire+timed
        home=fire*f["eff"]*(j==0);by=fire*f["eff"]*(j==1)
        a=cmath.exp(1j*phase);b=complex(x,y);vals=[home,by,fire-home-by,timed,
              home*a.real,home*a.imag,home*x,home*y,home*z]
        for v in (a.conjugate()*b,a.conjugate()**2*b):vals.extend((home*v.real,home*v.imag))
        active=released>=2 and w!="jammed"
        compliance=t*(n-t)/n*f["spring_extension_at_unit_force"]
        if active:compliance=1/(1/compliance+1/f["bridge_extension_at_unit_force"])
        vals.extend((done*entries,done*entries-home,done*(entries>0)-home,done*bool(first),fire,
                     fire+(surv[lag][1] if k==NGRANT else 0.),done*wait,done*overlap,done*z/2,done*totalimp,done*released,
                     done*released*f["work_quanta"],done*released*f["bond_retained"],done*released*f["heat"],
                     done*contention,done*(1 if active else min(t,n-t))*f["rod"],done*compliance))
        ret.append(vals);profile.append((k,tnew,still,released-old));still-=done
    return np.array(ret),profile

def main():
    f=fit();out=[];res=[];prof=[]
    for w in WORLDS:
        for r in ROUTES:
            sums=np.zeros((NGRANT,len(FIELDS)))
            for seed in range(32):
                prob=math.prod(f[f"launch{i}"] if b else 1-f[f"launch{i}"] for i,b in enumerate(seed_bits(seed)))
                rows,pr=predict(w,r,seed,f);sums+=prob*rows
                for k,elapsed,survival,release in pr:prof.append(dict(world=w,route=r,seed=seed,weight=prob,grant=k,elapsed=elapsed,quanta=release,mass_at_grant=prob*survival,expected_release=prob*survival*release))
            for k,vs in enumerate(sums,1):out.append(dict(world=w,route=r,receipt=k,**dict(zip(FIELDS,map(float,vs)))))
            res.append(dict(world=w,route=r,**thermo(sums[:,FIELDS.index("one")].sum(),f["sites"],f["excitations"])))
    table("forecast.csv",out);table("profile-forecast.csv",prof);table("reset-forecast.csv",res)
if __name__=="__main__":main()
