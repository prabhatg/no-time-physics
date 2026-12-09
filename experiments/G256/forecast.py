"""Closed intervals for an unknown dwell compatible with local instruments."""
import csv
import math
from apparatus import emit

HORIZON=12.
KEYS={'T192':('rotor','doublet'),'T193':('rotor','doublet'),'T194':('real','imag'),
      'G256':('length',),'G257':('backup_work','heat')}
RULES={'T192':('backup','primary_stopped'),'T193':('backup_spring','backup'),
       'T194':('backup_spring','backup'),'G256':('backup','fixed_mount'),'G257':('backup_spring','omit_drive')}

def intersect(a,b):
    low=max(a[0],b[0]);high=min(a[1],b[1])
    if low<=high+1e-11:return (low,max(low,high))
    return None

def intervals(rec,rule,power,rate):
    if rule=='primary_stopped':return [(0.,HORIZON)]
    bank=float(rec['initial_bank']);k=float(rec['spring_rate'])
    phase=int(rec['phase_bin']);meter=int(rec['charge_bin']);spring=int(rec['spring_bin'])
    lifetime=bank/power;live=(0.,min(HORIZON,lifetime))
    # Rounded-down charge reading and phase on the circle. Include both bin
    # edges conservatively. Charging after release is outside the model.
    charge=((bank-(meter+1)/250)/power,(bank-meter/250)/power)
    possible=[]
    l=intersect(live,charge)
    if l is not None:
        for n in range(math.ceil(rate*lifetime)+1):
            piece=intersect(l,((n+phase/128)/rate,(n+(phase+1)/128)/rate))
            if piece:possible.append(piece)
    endphase=rate*lifetime%1
    if lifetime<=HORIZON and meter==0 and phase/128-1e-12<=endphase<=(phase+1)/128+1e-12:
        possible.append((lifetime,HORIZON))
    if rule in ('backup_spring','omit_drive'):
        low=max(0.,-math.log((spring+1)/256)/k)
        high=-math.log(spring/256)/k if spring else HORIZON
        possible=[q for p in possible if (q:=intersect(p,(low,high))) is not None]
    if not possible:raise ValueError(f"inconsistent meters for {rec['id']}")
    return possible

def phases(t,k):
    integrated=t+math.expm1(-k*t)/k
    return .73*t+.22*integrated,.51*t-.16*integrated

def at(t,key,rec,rule,power):
    k=float(rec['spring_rate']);gap=float(rec['mount_gap'])
    r,d=phases(t,k)
    debit=min(float(rec['initial_bank']),power*t)
    if key=='rotor':return r
    if key=='doublet':return d
    if key in ('real','imag'):return r-d+.35*t  # monotone unwrapped fringe phase
    if key=='length':return (1.6 if rule=='fixed_mount' else gap)+math.exp(-k*t)
    if key=='backup_work':return 0. if rule=='omit_drive' else debit
    return -math.expm1(-2*k*t)+(0. if rule=='omit_drive' else debit)

def envelope(key,rec,rule,power,possible):
    values=[]
    for t1,t2 in possible:
        a=at(t1,key,rec,rule,power);b=at(t2,key,rec,rule,power)
        if key in ('real','imag'):
            offset=0 if key=='real' else math.pi/2
            trig=math.cos if key=='real' else math.sin
            extremums=range(math.ceil((a-offset)/math.pi),math.floor((b-offset)/math.pi)+1)
            values.extend([trig(a),trig(b)]+[(-1)**n for n in extremums])
        else:values.extend((a,b))
    return min(values), max(values)

def forecast(eid):
    with open('reference-pilot.csv') as f:pilots=list(csv.DictReader(f))
    span=sum(float(r['primary_cycles']) for r in pilots)
    power=sum(float(r['battery_debit']) for r in pilots)/span
    rate=sum(float(r['backup_cycles']) for r in pilots)/span
    rows=[]
    with open('blind-meters.csv') as f:
        for rec in csv.DictReader(f):
            for rule in RULES[eid]:
                pieces=intervals(rec,rule,power,rate)
                for key in KEYS[eid]:
                    low,high=envelope(key,rec,rule,power,pieces)
                    rows.append((rec['id'],rule,key,min(x[0] for x in pieces),max(x[1] for x in pieces),
                                 low,high,(low+high)/2,(high-low)/2))
    emit('predictions.csv',['id','rule','reading','dwell_lo','dwell_hi','lower','upper','midpoint','halfwidth'],rows)
