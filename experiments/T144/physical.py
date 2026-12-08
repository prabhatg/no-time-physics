"""Hidden evaluator: explicit 3-by-3 proposals and full winning-wait trajectories."""
import math
import sys
import numpy as np
from shared import *

TRUE = dict(left=.46, right=.55, step0=.70, step1=.64, eff=.79, rotor_rest=.095,
            rotor_kick=.31, doublet_rest=.190, doublet_kick=.62)
N = 262144


def short():
    rng = np.random.Generator(np.random.PCG64(47707))
    out = {k: {"hits":int(rng.binomial(N,TRUE[k])), "tries":N}
           for k in ("left","right","step0","step1","eff")}
    out["rest"] = {s: [math.cos(TRUE[k]),math.sin(TRUE[k])] for s,k in
                   (("rotor","rotor_rest"),("doublet","doublet_rest"))}
    # One initially cold, opposed swap at the instrumented port; one attempt before contact.
    incoming, shuttle, battery, bond, heat = 1, -1, 4, 0, 0
    incoming, shuttle = shuttle, incoming
    if abs(incoming - 1) == 2:
        bond,heat,battery = 3,1,0
    out["strong_contact"] = dict(store_before_quanta=4,store_after_quanta=battery,
        bond_before_quanta=0,bond_after_quanta=bond,heat_received_quanta=heat,
        p_before=1,p_after=incoming,shuttle_before=-1,shuttle_after=shuttle,
        held_attempt_subrounds=1,rotor=[math.cos(.095+.31),math.sin(.095+.31)],
        doublet=[math.cos(.190+.62),math.sin(.190+.62)])
    out["probe"] = dict(one_rod_placements=1,unit_current=1,one_bond_voltage=1)
    write_json("short-records.json",out)


def probes(n,t,active,world):
    edges = sorted({tuple(sorted((j,(j+1)%n))) for j in range(n)})
    if active and world!="isolated":
        edges.append((0,t))
    adj=[set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    front={0}; reached=set(front); rounds=0
    while t not in reached:
        front=set.union(*(adj[x] for x in front))-reached
        reached.update(front)
        rounds+=1
    lap=np.diag([len(x) for x in adj]).astype(float)
    for a,b in edges:
        lap[a,b]=lap[b,a]=-1
    # Home carries +1 current, target is grounded and removes one unit.
    mask=[i for i in range(n) if i!=t]
    rhs=np.zeros(n); rhs[0]=1
    volts=np.zeros(n); volts[mask]=np.linalg.solve(lap[np.ix_(mask,mask)],rhs[mask])
    assert abs(sum(volts[0]-volts[b] for b in adj[0])-1)<1e-12
    return rounds,volts[0],edges,volts


def winner_weights(q_left,q_right,p,world):
    # Joint timer distribution on a local contender pair. Both proposal packets
    # expire at delay 3, and tie resolution consumes both packets.
    fr=lambda q:(q,(1-q)*q,(1-q)**2)
    L,R=fr(q_left),fr(q_right)
    wins=np.zeros((6,len(p)))
    for il in range(3):
        for ir in range(3):
            w=L[il]*R[ir]
            if il==ir:
                lshare=(p<0).astype(float) if world=="priority" else .5
                wins[il]+=w*lshare
                wins[3+ir]+=w*(1-lshare)
            elif il<ir:
                wins[il]+=w
            else:
                wins[3+ir]+=w
    assert np.max(abs(wins.sum(axis=0)-1))<1e-12
    return wins


def first_fire(first_hit, step):
    # Explicit pointer-state recursion over receipts after the actual arm.
    p0,p1=1.,0.
    for _ in range(step-first_hit-1):
        p0,p1=(1-TRUE["step0"])*p0,(1-TRUE["step1"])*p1+TRUE["step0"]*p0
    return p1*TRUE["step1"] if step>first_hit else 0.


def after(first_hit,step):
    p0,p1=1.,0.
    for _ in range(max(0,step-first_hit)):
        p0,p1=(1-TRUE["step0"])*p0,(1-TRUE["step1"])*p1+TRUE["step0"]*p0
    return p0,p1


def apparatus(world,route,geom):
    n,t,prep=ROUTES[route]
    outcomes=np.zeros((2,HORIZON,len(FIELDS)))
    weight=np.ones(1)
    one=np.ones(1)
    pos=np.array([1]); p=np.array([1]); bits=np.array([sum((v==1)<<i for i,v in enumerate(prep))])
    latch=np.array([False]); prev=np.zeros(1,dtype=bool); hits=np.array([0]); first=np.array([99])
    race=np.zeros(1); A=one.astype(complex)
    # B is a separately propagated doublet spinor with normalized amplitudes.
    low=A/math.sqrt(2); high=low.copy()
    hit_law={}; encounter_rows=[]; words=[]; code=np.array([0])
    rods=np.array([geom[i][0] for i in (0,1)]); ohms=np.array([geom[i][1] for i in (0,1)])
    for step in range(1,HORIZON+1):
        is_live=latch & (world!="isolated")
        L=TRUE["left"]+np.where(p<0,.11,-.04)+.08*(is_live & (pos==t))
        R=TRUE["right"]+np.where(p>0,.11,-.04)+.08*(is_live & (pos==0))
        win=winner_weights(L,R,p,world)
        count=len(pos)
        RPT=lambda x:np.tile(x,6)
        direction=np.repeat([-1,-1,-1,1,1,1],count)
        delay=np.repeat([1,2,3,1,2,3],count)
        weight=RPT(weight)*win.ravel()
        old=RPT(pos); p=RPT(p); latch=RPT(latch); bits=RPT(bits)
        pos=(old+direction)%n
        if world!="isolated":
            pos=np.where(latch & (old==0)&(direction>0),t,pos)
            pos=np.where(latch & (old==t)&(direction<0),0,pos)
        struck=2*((bits>>pos)&1)-1
        strong=(p!=struck)
        code=3*RPT(code)+np.where(struck<p,1,np.where(struck>p,2,0))
        bits=bits^(strong.astype(int)<<pos)
        # Equal masses make swap conserve total momentum and finite kinetic energy.
        assert np.all(p+struck==struck+2*((bits>>pos)&1)-1)
        p=struck
        opened=(pos==0)&strong&(~latch); latch=latch|opened
        hits=RPT(hits)+(pos==0); first=RPT(first)
        first=np.where((pos==0)&(first==99),step,first)
        prior=RPT(prev); prev=strong
        rotor_angle=TRUE["rotor_rest"]*delay+TRUE["rotor_kick"]*strong
        A=RPT(A)*(np.cos(rotor_angle)+1j*np.sin(rotor_angle))
        # Phase splitting of an adiabatically dressed auxiliary doublet in fixed detuning units:
        # sqrt(1+intensity)-1; a preceding impulse leaves a metastable population for one encounter.
        intensity=strong*(1+.75*prior*(world!="quenched"))
        kin=TRUE["doublet_kick"]/(math.sqrt(2)-1)
        phi=TRUE["doublet_rest"]*delay+kin*(np.hypot(1,np.sqrt(intensity))-1)
        low=RPT(low)*np.exp(-.5j*phi); high=RPT(high)*np.exp(.5j*phi)
        B=2*low.conj()*high
        race=RPT(race)+delay/8
        hit_law[step]=weight[first==step].sum()
        for sign in (-1,1):
            for gap in (1,2,3):
                q=weight*((direction==sign)&(delay==gap))
                encounter_rows.append(dict(world=world,route=route,receipt=step,port=sign,
                    wait=gap,mass=float(q.sum()),strong_mass=float(q@strong),
                    first_open_mass=float(q@opened),home_mass=float(q@(pos==0))))
        for di in range(2):
            fire=np.zeros(len(pos)); timeout=np.zeros(len(pos)); partial=np.zeros(len(pos)); arm_timeout=np.zeros(len(pos))
            for f in range(1,step+1):
                prob=(first==f) if di==0 else hit_law[f]
                fire+=prob*first_fire(f,step)
                if step==HORIZON:
                    p0,p1=after(f,step)
                    timeout+=prob*(p0+p1);partial+=prob*p1;arm_timeout+=prob*(p0+p1)
            if step==HORIZON:
                timeout+=((first==99) if di==0 else max(0,1-sum(hit_law.values())))
            home=fire*TRUE["eff"]*(pos==0); bypass=fire*TRUE["eff"]*(pos==t)
            if di==0 and EID=="T142":
                for z,mass in enumerate(np.bincount(code,weights=weight*home)):
                    if mass<=0: continue
                    num=z; symbols=[]
                    for _ in range(step):
                        num,x=divmod(num,3)
                        symbols.append("0-+"[x])
                    words.append(dict(world=world,route=route,receipt=step,word="".join(reversed(symbols)),home_mass=float(mass)))
            blank=fire-home-bypass; stop=fire+timeout
            arm=fire+arm_timeout; pointer=2*fire+partial
            drive=.25*arm+.125*fire+.125*home+.25*bypass
            reset=pointer+.25*arm
            means=[home,bypass,blank,timeout]
            for z in (A,B,A.conj()*B,A.conj()**2*B):
                means.extend((home*z.real,home*z.imag))
            means.extend((hits*stop,hits*stop-home,(hits>0)*stop-home,fire,arm,pointer,
                          race*stop,drive,reset,pointer+drive,4*latch*stop,3*latch*stop,
                          1*latch*stop,latch*stop,rods[latch.astype(int)]*stop,ohms[latch.astype(int)]*stop))
            outcomes[di,step-1]=[float(weight@v) for v in means]
    assert np.max(abs(outcomes[:,:,:4].sum(axis=(1,2))-1))<1e-10
    return [meter_row(world,route,det,step+1,outcomes[d,step]) for d,det in enumerate(DETECTORS)
            for step in range(HORIZON)],encounter_rows,words


def held():
    observations=[]; contacts=[]; circuits=[]; words=[]
    for w in WORLDS:
        for route,(n,t,_) in ROUTES.items():
            geom=[probes(n,t,i,w) for i in (0,1)]
            for active,(rod,resist,edges,v) in enumerate(geom):
                for a,b in edges:
                    circuits.append(dict(world=w,route=route,open=active,home=0,target=t,a=a,b=b,
                                     voltage_a=float(v[a]),voltage_b=float(v[b]),rod=rod,home_voltage=float(resist)))
            out,rec,path=apparatus(w,route,geom)
            words.extend(path)
            observations.extend(out); contacts.extend(rec)
    if EID=="T142": table("capture-words.csv",words)
    table("raw-outputs.csv",observations); table("contact-records.csv",contacts); table("rod-circuit.csv",circuits)


if __name__=="__main__":
    {"short":short,"held":held}[sys.argv[1]]()
