"""Analytic amplitude and port predictions, with no star-network evaluator."""
import csv
from fractions import Fraction as F
import itertools

# Angle in multiples of pi/3. A crossed cell adds one. A straight cell reflects.
cosine=(F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2))
phases={'fixed':[0],'flip':[2],'four':[0,1,2,3]}
axes='XY'
labels=['20','02','11','10','01','00','B']
parity=dict(zip(labels,[1,1,-1,0,0,0,0]))
def ideal(c):
    n=0
    for step in c['chain']:
        if step=='X': n+=1
        if step=='O': n=1-n
    t=cosine[n%6]*int(c['gate_sign'])**sum(x in 'XO' for x in c['chain'])
    # After the first cell the two path amplitudes for final return are
    # -1/4 and -3/4. Marking the second removes its reference coherence.
    return (F(-1,4),F(5,8)) if c['mark']=='keep' else (t,t*t)
def spectra(s,a,h,which,angle,axis):
    prob=F(1) if which=='witness' else s
    amp=a if which=='active' else F(1)
    p=h if which=='active' else F(1)
    z=prob*amp*[1,0,-1,0][(angle-axis)%4]
    w=prob**2*p
    return [(1+w+2*z)/8]*2+[(1+w-2*z)/4]+[prob*(1-prob)/2]*2+[(1-prob)**2/2,prob**2*(1-p)/2]
def make(c):
    name=c['case']
    S=F(3,5)**int(c['stages'])
    a,h=ideal(c)
    drift=phases[c['drift']]
    def flip(which):
        return c['private']=='stable' or (c['private']=='keyed' and which=='active')
    def corr(which):
        return S*(a if which=='active' else 1)*(-1 if flip(which) else 1)
    v=corr('active')
    ref=corr('control')
    raw=v*sum([1,0,-1,0][i] for i in drift)/len(drift)
    dark=c['mask']=='lose_X'
    record=F(3,8)*S*S if c['mark']=='keep' else 0
    yield [name,S,S**2*h,1-S,S*S*(1-h)/2,raw,v,ref,'NA' if dark else v/ref,
           'withhold' if dark else ('negative' if v/ref<0 else 'positive'),record,
           F(1,2) if dark else 0,2,4-(1-S)-S*S*(1-h)]
    for setting,which in itertools.product(range(2),['active','control']):
        out={}
        for i in drift:
            A=spectra(S,a,h,which,i+2*flip(which),setting)
            B=spectra(S,a,h,'witness',i,setting)
            for x,y in itertools.product(range(7),range(3)):
                key=labels[x],labels[y]
                out[key]=out.get(key,F(0))+A[x]*B[y]/len(drift)
        for (x,y),p in out.items():
            yield [name,which,axes[setting],x,y,p]

if __name__=='__main__':
    with open('cases.csv') as f,open('forecast.csv','w',newline='') as g,open('port_forecast.csv','w',newline='') as k:
        main=csv.writer(g,lineterminator='\n')
        ports=csv.writer(k,lineterminator='\n')
        main.writerow('case survival double field bound raw_X corr control ratio call mark missing latch_heat detector_energy'.split())
        ports.writerow('case cartridge axis test witness probability'.split())
        for c in csv.DictReader(f):
            records=make(c)
            main.writerow(next(records))
            ports.writerows(records)
