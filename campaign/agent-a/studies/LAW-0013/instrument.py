"""Full amplitude representation of two physically distinct local instruments."""
import json
import math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
d=json.loads((ROOT/"design.json").read_text())
theta=math.pi/4
twist={"zero":0.,"active":math.pi/2}
rng=np.random.Generator(np.random.PCG64(d["acquisition_seed"]))


def contact(state,a,b,phase):
    updated=np.zeros_like(state)
    for label,amp in enumerate(state):
        x,y=(label>>a)&1,(label>>b)&1
        if x==y:
            updated[label]+=amp*(np.exp(1j*phase) if x else 1)
        else:
            updated[label]+=amp*math.cos(theta)
            updated[label^(1<<a)^(1<<b)]-=amp*1j*math.sin(theta)
    return updated


def cycle(arm,m,phi):
    arm=contact(arm,0,1,phi)
    for _ in range(m):
        arm=contact(arm,1,2,phi)
    return arm


def interferometer(m,n,phi):
    # Explicit path amplitudes on a bypass plus a physically active three-site memory.
    arms=np.zeros((2,8),dtype=complex)
    arms[:,1]=1/math.sqrt(2)
    for _ in range(n):
        arms[1]=cycle(arms[1],m,phi)
    port=np.array([(arms[0]+arms[1])/math.sqrt(2),(arms[0]-arms[1])/math.sqrt(2)])
    assert np.allclose(np.linalg.norm(port),1)
    return np.sum(abs(port[1])**2)


def latch(m,n,phi):
    alive=np.zeros(16,dtype=complex)
    alive[5]=1
    arrivals=[]
    for _ in range(n):
        # The catch cell is initially empty. A real detector latches the event
        # and stops the branch so no later absorption is counted on that same issue.
        alive=contact(cycle(alive,m,phi),2,3,phi)
        for label,val in enumerate(alive):
            if label.bit_count()!=2 and abs(val)>1e-14:
                raise ValueError("Unclosed excitation ledger")
        arrivals.append(float(np.sum(abs(alive[8:])**2)))
        alive[8:]=0
    probabilities=np.array(arrivals+[float(np.sum(abs(alive)**2))])
    assert abs(probabilities.sum()-1)<2e-13
    return probabilities/probabilities.sum()


records={}
for case,m,n,switch in d["cases"]:
    phi=twist[switch]
    count=d["issues_per_reader"]
    pneg=interferometer(m,n,phi)
    pfirst=latch(m,n,phi)
    minus=int(rng.binomial(count,pneg))
    raw=rng.multinomial(count,pfirst)
    caught=int(count-raw[-1])
    records[case]={"issued_per_reader":count,"port_plus":count-minus,"port_minus":minus,
                   "clicks_by_lap_and_uncaught":raw.tolist(),"missing_ports":0,"missing_latches":0,
                   "initial_latch_device_quanta":2*count,"irreversible_catch_quanta":caught,
                   "terminal_other_quanta":2*count-caught,"registered_slot_limit":n}
(ROOT/"readings.json").write_text(json.dumps(records,indent=2)+"\n")
