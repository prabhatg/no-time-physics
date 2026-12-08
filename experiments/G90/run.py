"""G90: four counters rendezvous without a coordinate-time scheduler."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from math import floor,isqrt,sqrt
from pathlib import Path
from rays import ROUTES,CLOCKS,base_track,fly,impulses,source
from joins import compile_graph,fire


def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def chart(route,spec):
    height,mass,py=spec;E0=isqrt(mass**2+py**2)
    t=x=F(0); proper=F(0);threshold=height*E0/py;hits=[];alternate=0.
    for i,(target,lam) in enumerate(route):
        v=(lam**2-1)/(lam**2+1); gamma=(lam+1/lam)/2
        assert gamma**2*(1-v*v)==1
        travel=(target-x)/v; before=proper;proper+=travel/gamma
        while threshold<=proper:
            at=(threshold-before)*gamma
            tt,xx=t+at,x+v*at
            y=height if len(hits)%2==0 else F(0)
            hits.append((tt-xx,tt+xx,y,i));threshold+=height*E0/py
        # Derived y rate for the alternative local massive dispersion.
        alternate+=float(travel)*sqrt(1-float(v*v)/2)
        t+=travel;x=F(target)
    return t,proper,hits,alternate


def main():
    all_read=[];rays=[];checks=[];led=[];pred=[];budgets=[]
    initial=source();home={clock:fly(initial,spec) for clock,spec in CLOCKS.items()}
    for raw,clock,period in [(home['light'],'light',6),(home['matter'],'matter',5)]:
        assert sum(1 for u,v,y,_ in raw if u<=30 and y==0)==30//period
    for name,route in ROUTES.items():
        legs=base_track(route);end=legs[-1][1];assert end[0]==end[1]
        events=defaultdict(list);events[(F(0),F(0))].append('launch');events[end].append('return')
        expected={};alt={}
        for clock,spec in CLOCKS.items():
            away=fly(legs,spec);time,proper,oracle,alt_progress=chart(route,spec)
            match=away==oracle
            checks.append(dict(route=name,check='all_ray_hits_'+clock,passed=match));assert match
            period=2*spec[0]*isqrt(spec[1]**2+spec[2]**2)/spec[2]
            expected['home_'+clock]=time//period;expected['mobile_'+clock]=proper//period
            alt[clock]=(proper//period if clock=='light' else floor(alt_progress/float(period)+1e-12))
            for dev,trace in [('home',home[clock]),('mobile',away)]:
                for u,v,y,leg in trace:
                    rays.append(dict(route=name,platform=dev,clock=clock,u=u,v=v,wall='base' if y==0 else 'upper',y=y,leg=leg))
                    if y==0:events[u,v].append(dev+'_'+clock)
            for i,l,r,de,dp in impulses(route,spec):led.append(dict(route=name,clock=clock,kick=i,lambda_before=l,lambda_after=r,work=de,x_impulse=dp))
        ref=None
        for refine,boost,p in [(False,False,13),(True,False,751),(True,True,912),(False,True,218)]:
            graph=compile_graph(events,refine,boost,p)
            for priority in ('fifo','lifo','random'):
                data=fire(graph,priority,seed=871)
                if ref is None:ref=data
                ok=(ref==data==expected)
                checks.append(dict(route=name,check=f'join_{refine}_{boost}_{p}_{priority}',passed=ok));assert ok
        all_read.append(dict(route=name,home_light=ref['home_light'],mobile_light=ref['mobile_light'],
                            home_matter=ref['home_matter'],mobile_matter=ref['mobile_matter'],
                            alt_mobile_light=alt['light'],alt_mobile_matter=alt['matter'],
                            chart_home=time,chart_mobile=proper,chart_ratio=proper/time))
        for dev,duration in [('home',time),('mobile',proper)]:
            lower=max(6*ref[dev+'_light'],5*ref[dev+'_matter']);upper=min(6*(ref[dev+'_light']+1),5*(ref[dev+'_matter']+1))
            budgets.append(dict(route=name,platform=dev,lower_closed=lower,upper_open=upper,chart=duration,contains=lower<=duration<upper))
        pred.append(dict(test='held_counter_' + name,passed=ref==expected))
    pred.extend([dict(test='home_ten_traveler_eight',passed=(all_read[0]['home_light'],all_read[0]['mobile_light'])==(10,8)),
                 dict(test='rest_matched_alternative_differs_held_out',passed=any(r['mobile_matter']!=r['alt_mobile_matter'] for r in all_read[1:])),
                 dict(test='source_and_mobile_interval_brackets',passed=all(r['contains'] for r in budgets))])
    # If the flag has no order connection to any source tick, each insertion
    # position in the home chain is a valid linear extension of that product.
    schedules=[]
    for k in range(8):
        events=['launch']+['tick'+str(i) for i in range(k)]+['return']+['tick'+str(i) for i in range(k,7)]
        assert [n for n in events if n.startswith('tick')]==['tick'+str(i) for i in range(7)]
        schedules.append(dict(unconnected_home_reading=k,linear_extension=' '.join(events)))
    save('arrivals',all_read);save('ray_hits',rays);save('checks',checks);save('impulses',led);save('brackets',budgets);save('predictions',pred);save('unjoined',schedules)
    print('Frozen outcome groups:',sum(p['passed'] for p in pred),'of',len(pred),'passed.')

if __name__=='__main__':main()
