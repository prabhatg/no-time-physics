"""Time-domain population and detector-flux integration using the original apparatus."""
import csv
import json
import math
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()))
import driver as original
import numpy as np
from scipy.integrate import solve_ivp
P=json.loads(Path('phase/cases.json').read_text())
labels=['returned','no_exchange','missed','exhausted','in_phase','quadrature','span']
def measure(c,acc):
    if not c['fuel']:return [0,0,0,1,0,0,0],0.
    # Before the first reactive event there can only be reference toggles
    # and loss. Use the frozen labeled-bit energy exchange eligibility.
    n=min(c['gates'],c['fuel'])
    init=np.zeros(n+7);init[0]=1.
    a,b,_,_=original.microscope(c,0,c['fuel'])
    a*=c['barrier']*c['all'];b*=c['barrier']*c['all']
    edge=[]
    for t in range(n):
        z=c['fuel']-t
        _,_,g,d=original.microscope(c,0,z)
        g*=c['all']; d*=c['all']
        end_label='no_exchange' if t+1==c['gates'] else ('exhausted' if z==1 else '')
        # Evaluate each contact's actual write policy with the original
        # apparatus, including the last-token and over-capacity priorities.
        accepted=original.move(c,(0,0,t,z,0,False,False),0)[1]!='exhausted'
        edge.append((g,d,end_label,accepted))
    Lp=original.controlled_length(c,c['m']+1,True) if a else 0
    Lm=original.controlled_length(c,c['m']-1,True) if b else 0
    spec=json.loads(Path('phase/spectroscopy.json').read_text())
    energy=spec['gap']*c['gap']; hbar=spec['action_per_radian']
    def derivative(t,y):
        rates=np.zeros_like(y)
        # Evolve independently prepared |+x> under diagonal energies ±E/2.
        r=complex(math.cos(energy*t/(2*hbar)),math.sin(energy*t/(2*hbar)))
        coher=r*r
        for j,(g,d,end,accept) in enumerate(edge):
            prob=y[j];rates[j]-=prob*(a+b+g+d)
            if end:rates[n+labels.index(end)]+=prob*g
            else:rates[j+1]+=prob*g
            rates[n+2]+=prob*d
            if accept:
                flux=prob*(a+b)
                rates[n]+=flux;rates[n+4]+=flux*coher.real;rates[n+5]+=flux*coher.imag
                rates[n+6]+=prob*(a*Lp+b*Lm)
            else:rates[n+3]+=prob*(a+b)
        return rates
    # Constant watchdog alone bounds all unabsorbed mass by exp(-d*T).
    # Integrate a piecewise finite-horizon tail, ending once the actually
    # monitored transient probability is below 2e-14.
    terminal=0.; y=init; window=4./max(.3,a+b+c['all']*c['gamma'])
    for _ in range(80):
        sol=solve_ivp(derivative,(terminal,terminal+window),y,method='DOP853',
                      rtol=acc,atol=acc/50,max_step=min(window/3,.32/(abs(energy/hbar)+1e-8)))
        assert sol.success
        terminal+=window;y=sol.y[:,-1]
        tail=sum(abs(x) for x in y[:n])
        if tail<2e-14:return y[n:].tolist(),tail
    raise ValueError('Transient tail did not converge')
if __name__=='__main__':
    with open('phase/readings.csv','w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['case','channel','observed','refinement','unreturned_tail_bound'])
        for c in P:
            loose,_=measure(c,5e-8);tight,tail=measure(c,2e-10)
            for label,a,b in zip(labels,tight,loose):wr.writerow([c['name'],label,a,a-b,tail])
