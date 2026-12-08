"""Predict from short readings and build commands; independent analytic local race and circuit reductions."""
import cmath
import math
from collections import defaultdict
from shared import *


def fit():
    obs=read_json("short-records.json")
    out={k:obs[k]["hits"]/obs[k]["tries"] for k in ("left","right","step0","step1","eff")}
    for s in ("rotor","doublet"):
        rest=cmath.phase(complex(*obs["rest"][s]))
        out[s+"_rest"]=rest
        out[s+"_kick"]=cmath.phase(complex(*obs["strong_contact"][s]))-rest
    rec=obs["strong_contact"]
    out["release"]=rec["store_before_quanta"]-rec["store_after_quanta"]
    out["gain"]=rec["bond_after_quanta"]-rec["bond_before_quanta"]
    out["heat"]=rec["heat_received_quanta"]
    out["ohm"]=obs["probe"]["one_bond_voltage"]/obs["probe"]["unit_current"]
    out["rod"]=obs["probe"]["one_rod_placements"]
    write_json("fit.json",out)
    return out


def conditional_wait(ours,theirs,tie):
    def probabilities(q):
        return [q,(1-q)*q,(1-q)**2]
    a,b=probabilities(ours),probabilities(theirs)
    return [a[i]*(sum(b[i+1:])+tie*b[i]) for i in range(3)]


def records(route,world,f):
    n,t,prepared=ROUTES[route]
    # Full signed-impulse paths (2^7). Interval averaging is analytic conditional on the winner.
    layers=[[(1.,1,1,prepared,False,False,0,0,0.,(1+0j,)*4,"")]]
    first_mass=[0.]*(HORIZON+1)
    for receipt in range(1,HORIZON+1):
        layer=[]
        for weight,x,p,sh,latch,previous,visits,first,work,mom,word in layers[-1]:
            active=latch and world!="isolated"
            rate=[f["left"]+(.11 if p==-1 else -.04)+.08*(active and x==t),
                  f["right"]+(.11 if p==1 else -.04)+.08*(active and x==0)]
            for idx,side in enumerate((-1,1)):
                tie=(float(p==side) if world=="priority" else .5)
                waits=conditional_wait(rate[idx],rate[1-idx],tie)
                prob=sum(waits)
                if prob==0: continue
                dest=(x+side)%n
                if active and (x,side)==(0,1): dest=t
                if active and (x,side)==(t,-1): dest=0
                outgoing=sh[dest]
                strong=outgoing!=p
                stores=list(sh); stores[dest]=p
                now_open=latch or (dest==0 and strong)
                delta=outgoing-p
                action_a=f["rotor_kick"]*strong
                g=strong*(1+.75*(previous and world!="quenched"))
                # Rationalized dressed energy gap: g/(sqrt(1+g)+1).
                action_b=f["doublet_kick"]*g*(math.sqrt(2)+1)/(math.sqrt(1+g)+1)
                updates=[]
                for old,(ma,mb) in zip(mom,((1,0),(0,1),(-1,1),(-2,1))):
                    rest=ma*f["rotor_rest"]+mb*f["doublet_rest"]
                    cf=sum(v*cmath.exp(1j*rest*d) for d,v in enumerate(waits,1))/prob
                    updates.append(old*cf*cmath.exp(1j*(ma*action_a+mb*action_b)))
                first_here=(receipt if dest==0 and not first else first)
                w=weight*prob
                if first_here==receipt: first_mass[receipt]+=w
                race=work+sum(d*v for d,v in enumerate(waits,1))/(8*prob)
                layer.append((w,dest,outgoing,tuple(stores),now_open,strong,visits+(dest==0),
                              first_here,race,tuple(updates),word+("+" if delta>0 else "-" if delta<0 else "0")))
        layers.append(layer)
    return layers,first_mass


def pointer(n,p,q):
    # After n attempts, p0 is direct survival and p1 is the convolution of
    # the first success with all following unsuccessful second-stage trials.
    p0=(1-p)**n
    p1=sum((1-p)**j*p*(1-q)**(n-j-1) for j in range(n))
    return p0,p1


def model(route,world,f):
    n,t,_=ROUTES[route]
    layers,first_mass=records(route,world,f)
    out=[]; words=defaultdict(float)
    ring=t*(n-t)/n
    for det in DETECTORS:
        for k,l in enumerate(layers[1:],1):
            sums=[0.]*len(FIELDS)
            for w,x,p,sh,latch,strong,visits,first,race,mom,word in l:
                hits=([(first,1.)] if first else []) if det=="encounter" else list(enumerate(first_mass[1:k+1],1))
                fire=0.; timeout=0.; armed_timeout=0.; part=0.
                for h,prob in hits:
                    if h<k:
                        _,before=pointer(k-h-1,f["step0"],f["step1"])
                        fire+=prob*before*f["step1"]
                    if k==HORIZON:
                        p0,p1=pointer(k-h,f["step0"],f["step1"])
                        armed_timeout+=prob*(p0+p1); part+=prob*p1
                if k==HORIZON: timeout=armed_timeout+max(0,1-sum(z for _,z in hits))
                home=fire*f["eff"]*(x==0); bypass=fire*f["eff"]*(x==t)
                if det=="encounter" and home>0: words[k,word]+=w*home
                stop=fire+timeout
                arm=fire+armed_timeout
                pointer_cost=2*fire+part
                drive=.25*arm+.125*fire+.125*home+.25*bypass
                vals=[home,bypass,fire-home-bypass,timeout]
                for z in mom: vals.extend((home*z.real,home*z.imag))
                active=latch and world!="isolated"
                rod=1 if active else min(t,n-t)
                res=ring/(1+ring) if active else ring
                vals.extend((visits*stop,visits*stop-home,(visits>0)*stop-home,fire,arm,pointer_cost,
                           race*stop,drive,pointer_cost+.25*arm,pointer_cost+drive,
                           latch*f["release"]*stop,latch*f["gain"]*stop,latch*f["heat"]*stop,
                           latch*stop,rod*f["rod"]*stop,res*f["ohm"]*stop))
                for j,v in enumerate(vals): sums[j]+=w*v
            out.append(meter_row(world,route,det,k,sums))
    return out,[dict(world=world,route=route,receipt=k,word=s,home_mass=v) for (k,s),v in sorted(words.items())]


def main():
    f=fit(); out=[]; words=[]
    for world in WORLDS:
        for route in ROUTES:
            rows,word=model(route,world,f); out.extend(rows); words.extend(word)
    table("forecast.csv",out)
    if EID=="T142": table("forecast-words.csv",words)


if __name__=="__main__": main()
