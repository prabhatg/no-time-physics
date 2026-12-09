"""Paired receiver clocks, causal heat arrivals and an independently read spring."""
import cmath
import math
from itertools import product

# Issued calibration readings. Distance in rod pitches, time in reference cycles.
PILOTS = dict(length=1.0, stored_out=.5, stored_in=.625, heat_out=1.,
              heat_in=1.25, reference_turns=100, second_turns=131,
              spring_load=.6, spring_mark=.2, report_cost=.035,
              capture_cost=.12, reset_cost=.045, reference_per_cycle=.016)

def layouts():
    for length, bank, vent, fault in product((1.4, 2.35), (.29, .75), (.16,.46), (0,1,-1)):
        yield length, bank, vent, fault

def branches():
    # Thermal contact delay and first encounter outcome, independently prepared.
    for delay,p in ((.2,.65),(1.1,.35)):
        for attempt,q in ((1,.7),(2,.3)):
            yield delay,attempt,p*q

def forecast_branch(layout,delay,attempt,rule):
    length,bank,vent,fault=layout
    p=PILOTS
    arrival=length*(p['stored_out']+p['stored_in'])
    heat=delay+length*(p['heat_out']+p['heat_in'])
    if rule=='instant_heat':
        heat=delay+arrival
    spends=p['report_cost']+p['reset_cost']
    rate=p['reference_per_cycle']
    # Two independently powered oscillators each consume one rate per reference cycle.
    balance=bank
    attempts=0
    captured=0
    stop=3*arrival
    for j in range(1,3):
        if bank-2*rate*j*arrival-attempts*spends < spends+p['capture_cost']:
            break
        attempts+=1
        if j==attempt:
            captured=1
            stop=j*arrival
            break
    ref_work=min(max(0.,bank-attempts*spends-captured*p['capture_cost']),2*rate*stop)
    spent=ref_work+attempts*spends+captured*p['capture_cost']
    exposure=max(0.,stop-heat)
    exported=1-math.exp(-vent*exposure)
    integrated=exposure-exported/vent
    rotor=.73*stop+.22*integrated
    doublet=.51*stop-.16*integrated
    phase=(rotor-doublet)*1.0592833460160171+.4*exported
    mark=exported*p['spring_mark']/p['spring_load']
    return dict(stop=stop,rotor=rotor,doublet=doublet,real=math.cos(phase),imag=math.sin(phase),
                rod=mark,heat=exported,spent=spent,captured=captured,ref_work=ref_work,attempts=attempts)

def evaluate_branch(layout,delay,attempt,steps=480):
    length,bank,vent,fault=layout
    # Hidden laboratory reference. Traverse outgoing and incoming links separately.
    travel=length/2+length/1.6
    front=delay+length/1.+length/.8
    t=0.; battery=bank; metered=0.; caught=0; polls=0
    rphase=0.; dphase=0.; thermal=0.; deposit=0.; funded=0.
    for j in (1,2,3):
        end=j*travel
        # Split at the actual thermal encounter to avoid smoothing a discontinuity.
        for b in sorted(set([end]+([front] if t<front<end else []))):
            start=t
            dt=(b-start)/steps
            for k in range(steps):
                h=1-math.exp(-vent*dt) if start+dt*k>=front-1e-12 else 0.
                mid=thermal+(1-thermal)*h*.5
                rphase+=(.73+.22*mid)*dt
                dphase+=(.51-.16*mid)*dt
                thermal+=(1-thermal)*h
            cost=min(battery,.032*(b-t))
            funded+=cost/.032
            metered+=cost
            battery-=cost
            t=b
        if j<3 and battery>=.20-1e-12:
            polls+=1
            battery-=.08
            if j==attempt:
                caught=1
                battery-=.12
                break
    # Two terminal readheads on the finite reference supply. One deliberately
    # loses a turn or emits its opposite sign, causing a two-count deficit.
    offset={0:0,1:1,-1:2}[fault] if funded>=1 else 0
    a=round(funded-offset,4)
    b=round((1.31*funded)%1,4)%1
    deposit=thermal
    angle=1.0592833460160171*(rphase-dphase)+.4*deposit
    return dict(stop=t,rotor=rphase,doublet=dphase,real=cmath.exp(1j*angle).real,
                imag=cmath.exp(1j*angle).imag,rod=deposit/3,heat=deposit,spent=bank-battery,
                captured=caught,ref_work=metered,attempts=polls,A=a,B=b,
                funded=funded,heat_arrival=front)

def repair(rec,layout,rule):
    a,b=rec['A'],rec['B']
    ratio=PILOTS['second_turns']/PILOTS['reference_turns']
    if rule=='single_reference':
        duration=a
    else:
        duration=min((a+k for k in range(3)),key=lambda t:abs((ratio*t-b+.5)%1-.5))
    released=max(0.,min(.999999,3*round(rec['rod'],5)))
    thermal_age=-math.log1p(-released)/layout[2]
    integral=thermal_age-released/layout[2]
    return {'rotor':.73*duration+.22*integral,'doublet':.51*duration-.16*integral}

def run(eid,mode):
    keys={'T182':['rotor','doublet','captured'],'T183':['rotor','doublet'],
          'T184':['real','imag'],'G246':['rod'],'G247':['heat','spent','ref_work']}[eid]
    rows=[]
    for l in layouts():
        label='L%s-bank%s-vent%s-fault%s'%l
        if eid=='T183':
            if mode=='predict': continue  # Conditional reconstruction is explicitly post-encounter.
            for delay,j,w in branches():
                rec=evaluate_branch(l,delay,j)
                for rule in ('dual_reference','single_reference'):
                    out=repair(rec,l,rule)
                    for k in keys:
                        rows.append((label+f'-delay{delay}-try{j}',rule,k,out[k],rec[k],.01))
            continue
        for rule in ('directional','instant_heat','no_receiver_work'):
            outputs={k:0 for k in keys}
            for delay,j,w in branches():
                rec=(forecast_branch(l,delay,j,rule) if mode=='predict'
                     else evaluate_branch(l,delay,j))
                if mode=='predict' and rule=='no_receiver_work':
                    rec['spent']=rec['ref_work']=0.
                for k in keys: outputs[k]+=w*rec[k]
            for k in keys: rows.append((label,rule,k,outputs[k],.01))
    return rows
