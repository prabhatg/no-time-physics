"""Canonical replay of each granted lane's causal past plus an absorbing thermal meter."""
import argparse
import cmath
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
from independent import read,write

ROUTES={'mica':(((0,1),(2,)),((0,),(1,2)),(-1,1,-1,1,1),(1,-1,1,-1,-1)),
        'basalt':(((1,2,3),(0,2)),((0,1),(2,3)),(1,-1,1,-1,-1),(-1,1,-1,1,1))}
def causal(route,world,seed,grants):
    c=ROUTES[route];store=[list(c[2]),list(c[3])];p=[1,-1];coins=[(seed>>i)&1 for i in (0,1)]
    path=[[],[]];latched=False;home=-1;A=1+0j;B=1+0j;z=0.;stress=0
    def launch(i):
        selected=c[i][(p[i]>0)^bool(coins[i])]
        path[i]=[4] if latched and world!='isolated' and i==0 and len(selected)>1 else selected
        coins[i]=1-coins[i]
    def advance(kick):
        nonlocal A,B,z,stress
        stress=stress+1 if kick else 0
        A*=cmath.exp(1j*(.11+.24*bool(kick)))
        V=B*cmath.exp(1j*(.22+.48*bool(kick)));y=V.imag
        if stress>=2 and world!='cold_only':
            ang=math.copysign(.48,kick)*(-1 if world=='third' and stress>=3 else 1)
            y,z=math.cos(ang)*y-math.sin(ang)*z,math.sin(ang)*y+math.cos(ang)*z
        B=complex(V.real,y)
    for i in (0,1):launch(i)
    out=[]
    for g in grants:
        i='PS'.index(g)
        for addr in path[i]:
            old=p[i];p[i],store[i][addr]=store[i][addr],p[i]
            if i==0:advance(p[i]-old)
        pre=p[i];p[i],home=home,pre
        if i==0:advance(p[i]-pre)
        latched|=p[i]!=pre
        out.append((i,home,latched,A,B,z))
        launch(i)
    return out

def run(root,out):
    report=[];up=.76/(1+math.e);down=.76-up;Q=np.array([[1-up,up],[down,0.]])
    transient=[np.array([1.,0.])@np.linalg.matrix_power(Q,k) for k in range(8)]
    for exp in ('T157','T158','T159','G221','G222'):
        d=root/exp;tot=defaultdict(lambda:defaultdict(float));weights=defaultdict(float)
        schedule=defaultdict(lambda:[0,0,0.])
        for row in read(d/'causal-traces.csv'):
            world,route=row['world'],row['route'];key=world,route;sym=row['home_symbols']
            prob=float(row['weight']);seed=int(row['seeds'])
            curs=causal(route,world,seed,sym)
            weight=math.prod(p if seed&(1<<i) else 1-p for i,p in enumerate((.58,.43)))
            assert [v[1] for v in curs]==[1 if h=='+' else -1 for h in row['home_momenta']]
            for i in range(2,len(sym)):
                pp=.69 if curs[i-1][1]>0 else .31
                weight*=pp if sym[i]=='P' else 1-pp
            assert abs(weight-prob)<2e-11
            weights[key]+=prob
            pfirst=row['primary_first_events'];sfirst=row['secondary_first_events']
            assert ''.join(c for c in pfirst if c in 'PS')==sym==''.join(c for c in sfirst if c in 'PS')
            schedule[key][0]+=1;schedule[key][1]+=pfirst!=sfirst
            dif=max(abs(x-y) for x,y in zip([curs[-1][3].real,curs[-1][3].imag,curs[-1][4].real,curs[-1][4].imag,curs[-1][5]],
                                    [float(row['last_accepted_'+f]) for f in ['ax','ay','bx','by','bz']]))
            schedule[key][2]=max(schedule[key][2],dif);assert dif<2e-10
            first=sym.index('P');visits=0
            for j,(who,home,latch,a,b,z) in enumerate(curs):
                age=j-first;armed=age>=0
                fire=transient[age-1][1]*(1-down) if age>=1 else 0.
                y=transient[max(0,age)]
                timeout=y.sum() if j==len(curs)-1 else 0.;end=fire+timeout;visits+=who==0
                h=fire*.82*(who==0);bp=fire*.82*(who==1)
                vals=dict(home=h,bypass=bp,blank=fire-h-bp,timeout=timeout,entries=visits*end,missed=visits*end-h,missed_launches=(visits>0)*end-h,
                          armed=armed*end,read=fire,one=fire+(y[1] if timeout else 0),spin_work=end*z/2,
                          switch_work=4*latch*end,retained=3*latch*end,switch_heat=latch*end,bz=h*z)
                for prefix,v in [('a',a),('b',b),('e',a.conjugate()*b),('h',a.conjugate()**2*b)]:
                    vals[prefix+'x']=h*v.real;vals[prefix+'y']=h*v.imag
                for label,x in vals.items():tot[world,route,j+1][label]+=prob*x
        for row in read(d/'raw.csv'):
            world,route,j=row['world'],row['route'],int(row['receipt']);sub=tot[world,route,j]
            err=max(abs(float(row[k])-v) for k,v in sub.items());den=float(row['home'])
            cond=0.
            if den>=1e-6:
                for k in 'abeh':
                    ref=complex(float(row[k+'x']),float(row[k+'y']))/den
                    cand=complex(sub[k+'x'],sub[k+'y'])/sub['home'];cond=max(cond,abs(ref-cand))
            assert err<2e-9 and cond<2e-8 and abs(weights[world,route]-1)<2e-9
            n,changed,spin=schedule[world,route]
            report.append(dict(experiment=exp,world=world,route=route,grant=j,distinct_launch_records=n,
                different_private_schedules=changed,original_mass=weights[world,route],terminal_readout_error=spin,
                home=den,conditional_fringe_error=cond if den>=1e-6 else '',maximum_ledger_error=err))
    write(out,report)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();run(a.experiments,a.output)
