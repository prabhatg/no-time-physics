"""Isolated forecaster. Contract each independent excursion, use Bloch rotations and a killed two-state matrix."""
import cmath,math
import numpy as np
from shared import *

def calibrate():
    d=read_json("short-records.json"); f={k:v["hits"]/v["trials"] for k,v in d.items() if "trials" in v}
    for name,key in (("A","rotor"),("B","ramsey")):
        f[name+"r"]=cmath.phase(complex(*d["no_impulse"][key]))
        f[name+"k"]=cmath.phase(complex(*d["cold_strong"][key]))-f[name+"r"]
    pair=d["two_strong"]
    # Rotating a state initially in the equator, with negative second recoil.
    f["tilt"]=math.atan2(-2*pair["spin_work"]/d["workmeter"]["zeeman_gap"],pair["ramsey"][1])
    f.update(d["workmeter"]);write_json("fit.json",f);return f

def clock(state,impulse,w,f):
    phase,x,y,z,previous=state
    strong=impulse!=0; consecutive=previous+1 if strong else 0
    phase+=f["Ar"]+strong*f["Ak"]
    phi=f["Br"]+strong*f["Bk"]
    x,y=x*math.cos(phi)-y*math.sin(phi),x*math.sin(phi)+y*math.cos(phi)
    if consecutive>=2 and w!="cold_only":
        theta=math.copysign(f["tilt"],impulse)
        if w=="third" and consecutive>=3:theta=-theta
        y,z=y*math.cos(theta)-z*math.sin(theta),y*math.sin(theta)+z*math.cos(theta)
    return (phase,x,y,z,consecutive)

def paths(w,r,f):
    n,t,ports,prep=ROUTES[r]
    # The local outgoing ticket carries the branch-control snapshot. Other lane work
    # may be contracted away until its next actual docking exchange.
    rows=[np.zeros(len(FIELDS)) for _ in range(HORIZON)]
    transition=np.array([[1-f["up"],f["down"]],[f["up"],0.]])
    never=[np.linalg.matrix_power(transition,k)@np.array([1.,0.]) for k in range(HORIZON+1)]
    first=int(w=="reversed")
    for seed in range(4):
        s=digits(seed,2)
        sw=math.prod((f[key] if b else 1-f[key]) for key,b in zip(("emitP","emitS"),s))
        for g in range(2**(HORIZON-2)):
            seq=(first,1-first)+digits(g,HORIZON-2)
            weight=sw; home=-1;opened=False;visits=0
            instruments=(0.,1.,0.,0.,0)
            momentum=[1,-1];stores=[list(q) for q in prep];valves=list(s);gate=[False,False]
            for step,which in enumerate(seq,1):
                if step>=3:
                    left=f["grantPlus"] if home==1 else f["grantMinus"]
                    weight*=left if which==0 else 1-left
                p=momentum[which]; itinerary=ports[which][int((p>0)^bool(valves[which]))]
                if gate[which] and which==0 and len(itinerary)>1 and w!="isolated":itinerary=(4,)
                valves[which]=1-valves[which]
                for j in itinerary:
                    p,stores[which][j]=stores[which][j],p
                    if which==0:instruments=clock(instruments,p-stores[which][j],w,f)
                if which==0:instruments=clock(instruments,home-p,w,f)
                opened|=home!=p
                momentum[which],home=home,p
                gate[which]=opened
                visits+=which==0
                phase,x,y,z,_=instruments
                hstep=step-(2 if first else 1)
                fired=never[hstep-1][1]*(1-f["down"]) if hstep>0 else 0.
                left0,left1=never[max(hstep,0)]
                timed=(left0+left1) if step==HORIZON else 0.
                h=fired*f["eff"]*(which==0);bypass=fired*f["eff"]*(which==1)
                stop=timed+fired
                a=cmath.exp(1j*phase);b=complex(x,y)
                vals=[h,bypass,fired-h-bypass,timed,h*a.real,h*a.imag,h*x,h*y,h*z]
                for v in (a.conjugate()*b,a.conjugate()**2*b):vals.extend((h*v.real,h*v.imag))
                vals.extend((stop*visits,stop*visits-h,stop*(visits>0)-h,stop*(hstep>=0),fired,
                             fired+(left1 if step==HORIZON else 0),stop*z*f["zeeman_gap"]/2,
                             opened*f["spring"]*stop,opened*f["retained"]*stop,opened*f["heat"]*stop))
                active=opened and w!="isolated"
                rod=1 if active else min(t,n-t)
                R=t*(n-t)/n; R=R/(1+R) if active else R
                edges=n+int(active)
                vals.extend((rod*stop,edges*R*stop,(edges+2)*R*stop))
                # Each unchosen continuation prefix is enumerated repeatedly.
                repeat=2**(HORIZON-max(step,2))
                rows[step-1]+=weight*np.array(vals)/repeat
    return [dict(world=w,route=r,receipt=k,**dict(zip(FIELDS,map(float,row)))) for k,row in enumerate(rows,1)]

def reset_forecast(ob,f):
    p=ob["one"];g=f["gap"];G=f["reset_gap"];T=f["kBT"];nu=f["up"]+f["down"]
    equilibrium=1/(1+math.exp(G/T));end=p+nu*(equilibrium-p)
    entropy=lambda u:-u*math.log(u)-(1-u)*math.log1p(-u) if 0<u<1 else 0.
    return dict(input_one=p,residual_one=end,stroke_work=(G-g)*(p-end),heat_to_bath=G*(p-end),
                delta_energy=g*(end-p),entropy_production=entropy(end)-entropy(p)+G*(p-end)/T,
                minimum_additional_restore_work=T*entropy(end)-g*end,stroke_up=nu*equilibrium,
                stroke_down=nu*(1-equilibrium),forward_reverse_conditional_ratio=math.exp(-G/T),
                heat_absorbed_during_reading=g*p,latch_read_capture_drive=.2*ob["armed"]+.125*(ob["read"]+ob["home"])+.25*ob["bypass"])
def main():
    f=calibrate();rows=[];thermal=[]
    for w in WORLDS:
        for r in ROUTES:
            a=paths(w,r,f);rows.extend(a)
            totals={k:sum(v[k] for v in a) for k in FIELDS}
            thermal.append(dict(world=w,route=r,**reset_forecast(totals,f)))
    table("forecast.csv",rows);table("reset-forecast.csv",thermal)

if __name__=="__main__":main()
