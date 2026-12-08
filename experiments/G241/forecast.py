"""Pre-launch forecasts from calibrated phase per rod and finite release preparations."""
from model import *
import numpy as np
def chance(k,first):
    if not first:return 0.,float(k==H)
    n=k-first;p=.7;q=.62
    def states(m):return ((1-p)**m,sum((1-p)**j*p*(1-q)**(m-1-j) for j in range(m)))
    fired=states(n-1)[1]*q if n>0 else 0.
    return fired,sum(states(n)) if k==H else 0.
def trial(w,r,m,seed,f):
    n,target,ports,stock=ROUTES[r];stock=[list(s) for s in stock];mom,held,sticky=init(seed)
    s=(0.,1.,0.,0.);active=False;first=0;vis=0;holds=0;dist=0.;theta=.19;energy=0.;reads=0
    rows=[];pwrap=0.;phase0=theta
    def act(kind,span=0.,dp=0,dx=0.):
        nonlocal s,theta,reads,dist
        s=evolve(s,kind,span,dp,f,w,m);advanced=theta+span
        reads+=1+int(math.floor(advanced/(TAU/4)+1e-12)-math.floor(theta/(TAU/4)+1e-12))
        theta=advanced;dist+=abs(dx)
    for i in range(4):
        acts=[];favor=int(held<0)
        for j in (0,1):
            selected=int((mom[j]>0)^bool(i%2));L,R=ports[j][selected]
            nextp=stock[j][selected];stock[j][selected]=mom[j]
            ph=L/abs(mom[j]);end=ph+R/abs(nextp)
            acts.extend(((ph,0,j,nextp-mom[j]),(end,1,j,nextp)))
        acts.sort(key=lambda e:(e[0],e[1],e[2]!=favor));prev=0.
        for dur,tag,j,z in acts:
            if dur!=prev:act("free",(dur-prev)*f["flight"])
            prev=dur
            if not tag:
                if j==0:act("kick",dp=z)
                continue
            old=held;held=z;mom[j]=old;imp=old-z
            if j==0:act("kick",dp=imp)
            active|=abs(imp)>=2;act("grant");k=len(rows)+1
            if j==0:
                vis+=1
                if not first:first=k
            fire,timed=chance(k,first);hm=fire*f["q4"]*(j==0);bp=fire*f["q4"]*(j==1);stop=fire+timed
            a,b,sz,e,h=channels(s)
            vals=[hm,bp,fire-hm-bp,timed,hm*a.real,hm*a.imag,hm*b.real,hm*b.imag,hm*sz.real,hm*e.real,hm*e.imag,hm*h.real,hm*h.imag]
            switched=active and w!="isolated";R=target*(n-target)/n/f["K"];R=1/(1/R+f["K"]/2) if switched else R
            rod=f["rod"]*(1 if switched else min(target,n-target))
            vals.extend((stop*vis-hm,stop*(vis>0)-hm,stop*holds,stop*(theta-phase0)/TAU,stop*dist,stop*energy,
                         stop*.9*energy,stop*.1*energy,stop*rod,stop*R,stop*reads))
            rows.append(vals);pwrap+=stop*(holds>0)
        if i==3:break
        comp=1+.25*(abs(held)-1);length=(.5 if r=="cedar" else .75)*(1+.5*((i+int(mom[0]>0))%2))
        energy+=f["K"]*comp**2/2;angular=f["flight"]*length*math.sqrt(MASS[m])/comp
        act("out",angular,dx=length);slip=bool(sticky and i in (0,2) and w!="clear")
        holds+=slip;act("park",TAU*slip);act("back",angular,dx=-length)
    return np.array(rows),pwrap
def main():
    f=fits();writej("fit.json",f);rows=[];bath=[]
    for w in WORLDS:
      for r in ROUTES:
       for m in MASS:
        total=np.zeros((H,len(LABELS)));bit=0.
        for seed in range(16):
            a,h=trial(w,r,m,seed,f);p=seed_weight(seed,[f["q"+str(j)] for j in range(4)]);total+=p*a;bit+=p*h
        for i,vs in enumerate(total,1):rows.append(dict(world=w,route=r,material=m,grant=i,**dict(zip(LABELS,map(float,vs)))))
        bath.append(dict(world=w,route=r,material=m,initial_one=bit,residual=.25,heat=bit-.25,resonant_work=0.,pickup_drive=total[:,LABELS.index("samples")].sum()*.005))
    table("forecast.csv",rows);table("bath-forecast.csv",bath)
if __name__=="__main__":main()
