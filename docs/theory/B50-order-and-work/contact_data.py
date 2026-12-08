"""Rebuild the first geometrically eligible physical clock bins and all B47 work/rod records."""
import argparse
import cmath
import csv
import itertools
import math
from fractions import Fraction
from pathlib import Path
from predict import save

PREP={'opal':(-1,-1,1,1,-1),'indigo':(-1,-1,1,-1,1,1,-1)}
def read(path):
    with path.open() as f:return list(csv.DictReader(f))
def weights(l,r,momentum,world):
    left=[l,l*(1-l),(1-l)**2];right=[r,r*(1-r),(1-r)**2]
    ties=(momentum<0) if world=='priority' else .5
    return {(sgn,k+1):source[k]*(sum(other[k+1:])+share*other[k])
            for sgn,source,other,share in [(-1,left,right,ties),(1,right,left,1-ties)] for k in range(3)}
def third(route,world):
    prep=PREP[route];n=len(prep);far=n//2;accum=[]
    opening=.62/(math.sqrt(2)-1)
    for contacts in itertools.product(tuple(itertools.product((-1,1),(1,2,3))),repeat=3):
        stores=list(prep);pos,p=1,1;latched=last=False;weights_path=1.;theta=beta=0.;first=0
        for t,(direction,age) in enumerate(contacts,1):
            live=latched and world!='isolated'
            pl=.46+(.11 if p<0 else -.04)+.08*(live and pos==far)
            pr=.55+(.11 if p>0 else -.04)+.08*(live and pos==0)
            weights_path*=weights(pl,pr,p,world)[direction,age]
            if live and (pos,direction)==(0,1):pos=far
            elif live and (pos,direction)==(far,-1):pos=0
            else:pos=(pos+direction)%n
            p0=p;p,stores[pos]=stores[pos],p
            strong=(p!=p0)
            theta+=.095*age+.31*strong
            I=strong*(1+.75*(last and world!='quenched'))
            beta+=.19*age+opening*(math.sqrt(1+I)-1)
            first=first or (t if pos==0 else 0)
            latched|=bool(pos==0 and strong);last=strong
        accum.append((weights_path,pos,first,theta,beta))
    assert abs(sum(w for w,*_ in accum)-1)<1e-12
    first_mass=sum(w for w,pos,f,t,b in accum if f==1)
    result={}
    for detector in ('encounter','courier'):
        home=0.;v=[0j]*4
        for w,pos,f,t,b in accum:
            arm=float(f==1) if detector=='encounter' else first_mass
            mass=w*arm*.70*.64*.79*(pos==0)
            home+=mass
            for i,q in enumerate((t,b,b-t,b-2*t)):v[i]+=mass*cmath.exp(q*1j)
        result[detector]=(home,v)
    return result
def validate(root,out):
    collect=[]
    for exp in ('T142','T143','T144','G206','G207'):
        raw=read(root/exp/'raw-outputs.csv');by={}
        for row in raw:
            w,r,d,t=row['world'],row['route'],row['detector'],int(row['receipt'])
            if (w,r) not in by:by[w,r]=third(r,w)
            home,phases=by[w,r][d]
            mass=sum(float(row[k]) for k in ('home','bypass','blank','timeout'))
            n=len(PREP[r]);k=n//2;ohms=Fraction(k*(n-k),n)
            opened=float(row['open']);changed=0. if w=='isolated' else opened
            rho=float(ohms);chord=float(1/(1+1/ohms))
            checks=[abs(float(row['rod'])-((mass-changed)*k+changed)),
                    abs(float(row['resistance'])-((mass-changed)*rho+changed*chord))]
            for col,q in [('store_loss',4),('bond_gain',3),('bond_heat',1)]:
                checks.append(abs(float(row[col])-q*opened))
            checks.append(abs(float(row['entries'])-float(row['missed'])-float(row['home'])))
            checks.append(abs(float(row['cycle'])-(float(row['pointer'])+.25*float(row['armed'])+.125*float(row['fired'])+.125*float(row['home'])+.25*float(row['bypass']))))
            pcheck=0.
            if t==3:
                pcheck=abs(float(row['home'])-home)
                for v,name in zip(phases,'abeh'):
                    diff=complex(float(row[name+'x']),float(row[name+'y']))-v
                    # Score the actual conditional complex readings at 1e-6 per launch.
                    pcheck=max(pcheck,abs(diff)/(home if home>=1e-6 else 1.))
            assert max(checks)<2e-10 and pcheck<2e-9,(exp,w,r,d,t,checks,pcheck)
            collect.append(dict(experiment=exp,world=w,route=r,detector=d,receipt=t,
                                third_bin_conditional_error=pcheck if t==3 else '',
                                ledger_and_geometry_error=max(checks)))
    save(out,collect)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();validate(a.experiments,a.output)
