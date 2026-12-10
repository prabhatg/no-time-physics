"""Independent numeric check for the PROBE-0027 forecast tables, prior to reveal.
The primary was adopted verbatim at ec9909cf. This file uses no Agent B modules."""
import csv
import gzip
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import exp, log, sqrt, hypot
from statistics import mean, stdev

def count_only(trips,survey):
    # Integer sufficient statistics. A fixed dial origin changes the intercept.
    moments=defaultdict(lambda:[0]*5)
    with gzip.open(survey,'rt') as f:
        for r in csv.DictReader(f):
            x=int(r['id'])
            z=float(r['stamp'])*64
            assert z.is_integer()
            y=int(z)
            a=moments[int(r['trip']),r['species'],r['log']]
            a[0]+=1
            a[1]+=x
            a[2]+=y
            a[3]+=x*x
            a[4]+=x*y
    def line(m):
        n,x,y,xx,xy=m
        slope=F(n*xy-x*y,64*(n*xx-x*x))
        return (F(y,64)-slope*x)/n+F(1,128),slope
    rows={}
    with open(trips) as f:
        for r in csv.DictReader(f):
            for s in 'XY':
                key=r['trip']+'-'+s
                logs=[moments[int(r['trip']),s,k] for k in ('oh','oc','ph','bh','bc')]
                if min(m[0] for m in logs)<50:
                    rows[key]={'no_call':True}
                    continue
                (_,u),(_,v),(g,j),(a,h),(b,c)=map(line,logs)
                mark=int(r['turn_mark_'+s])+F(1,2)
                jump=(a-g)+(h-j)*mark
                if abs(1-h*c)<F(1,2000):
                    ratio=2/(u+h) if abs(u/h-1)<=F(1,2000) and abs(jump)<=3 else None
                else:
                    ratio=(b+c*a)/(a+h*b)
                rows[key]=dict(a_out=float(u),b_out=float(v),a_back=float(h),
                               b_back=float(c),jump=float(jump),
                               forecast=None if ratio is None else float(ratio),
                               receptions=[m[0] for m in logs])
    return rows

def energy_only(ladder):
    data=defaultdict(list)
    flags=dict(units=0,missing=0,not_closed=0)
    with gzip.open(ladder,'rt') as f:
        for r in csv.DictReader(f):
            n=int(r['n'])
            flags['units']+=1
            if r['status']!='ok':
                flags['missing']+=1
            elif int(r['carrier'])!=n or sum(int(r[k]) for k in ['carrier','partner','mount']):
                flags['not_closed']+=1
            else:
                data[r['state'],n,r['route']].append(int(r['steps'])/2+float(r['remainder']))
    cell={k:(mean(v),stdev(v)/sqrt(len(v))) for k,v in data.items()}
    y=[]; var=[]
    for n in (1,2,3):
        (a,da),(b,db)=[cell['g',i,'grouped'] for i in (n,-n)]
        y.append(9-(a+b)/2)
        var.append((da*da+db*db)/4)
    assert min(y)>0

    # With r=q^2 the profile derivative is a sum of increasing functions.
    # Each individual term vanishes at r = y(y+2m)/n^2. Bracket with their extrema.
    def fixed(m):
        pts=[(n*n,z,w) for n,z,w in zip((1,2,3),y,var)]
        roots=[z*(z+2*m)/k for k,z,w in pts]
        lo,hi=min(roots),max(roots)
        def residual(k,z,r):
            en=hypot(m,sqrt(k*r))
            return k*r/(en+m)-z,en
        for _ in range(55):
            r=(lo+hi)/2
            d=0
            for k,z,w in pts:
                v,en=residual(k,z,r)
                d+=k*v/(en*w)
            if d>0: hi=r
            else: lo=r
        r=(lo+hi)/2
        return sum(residual(k,z,r)[0]**2/w for k,z,w in pts),r

    left,right=log(1e-7),log(1e7)
    grid=[left+(right-left)*j/900 for j in range(901)]
    idx=min(range(901),key=lambda j:fixed(exp(grid[j]))[0])
    l,h=grid[max(0,idx-1)],grid[min(900,idx+1)]
    for _ in range(70):
        p=(2*l+h)/3; q=(l+2*h)/3
        if fixed(exp(p))[0]<fixed(exp(q))[0]:h=q
        else:l=p
    best=(l+h)/2
    chi=fixed(exp(best))[0]
    def edge(far,extra):
        if fixed(exp(far))[0]<=chi+9:return extra
        near=best
        for _ in range(62):
            centre=(far+near)/2
            if fixed(exp(centre))[0]>chi+9:far=centre
            else:near=centre
        return near
    low,high=edge(left,left),edge(right,log(1e10))
    masses=[exp(low+(high-low)*j/40) for j in range(41)]+[exp(best)]
    # If d=asinh(q*n/m), the return ratio is cosh((d1-d2)/2)/cosh((d1+d2)/2).
    from math import asinh,cosh
    vectors=[[asinh(n*sqrt(fixed(m)[1])/m) for n in [1,2,3]] for m in masses]
    intervals={}
    for i in range(3):
        for j in range(3):
            values=[cosh((t[i]-t[j])/2)/cosh((t[i]+t[j])/2) for t in vectors]
            intervals[str(i+1)+','+str(j+1)]=[min(values),max(values)]
    return dict(ledger_forecast=intervals,momentum_closure=flags,
                chi2_min=chi,best_mass=exp(best))

if __name__=='__main__':
    mode,*names=sys.argv[1:]
    if mode=='count': result=count_only(*names)
    elif mode=='energy': result=energy_only(*names)
    else: raise SystemExit('count trips.csv survey.csv.gz OR energy ladder.csv.gz')
    print(json.dumps(result,sort_keys=True,indent=1))
