from common import *
RULES=[('latch','always_ready'),('dual_spring','fast_only','slow_only'),('latch','always_ready'),
       ('latch','always_ready'),('latch','free_readout')]
def meters(t,bank):
    readings=[]
    for k in (1.2,.23):
        if bank<.012-1e-12:break
        bank-=.012
        readings.append((k,math.floor(256*math.exp(-k*t))))
    return readings,bank

def bounds(records,rule):
    lo,hi=0.,H
    for k,mark in records:
        if (rule=='fast_only' and k<1) or (rule=='slow_only' and k>1):continue
        lo=max(lo,-math.log((mark+1)/256)/k)
        if mark:hi=min(hi,-math.log(mark/256)/k)
    return lo,hi

def run(i,rule):
    for c in cases():
        measured=rule=='observe'
        t,polls,caught,bank=flight(c,measured,rule=='always_ready')
        records,left=meters(t,bank)
        if measured:
            phases=advance(lambda v,y:[.73+.22*(1-math.exp(-1.2*v)),.51-.16*(1-math.exp(-1.2*v))],t,[0.,0.])
        else:phases=angular(t)
        if i==0: vals=dict(rotor=phases[0],doublet=phases[1],capture=caught)
        if i==1:
            # Conditional: compiler reads only purchased endpoint marks.
            lo,hi=bounds(records,rule)
            vals={k:phases[j] if measured else (angular(lo)[j]+angular(hi)[j])/2 for j,k in enumerate(('rotor','doublet'))}
        if i==2:
            angle=CHI*(phases[0]-phases[1])+.35*t
            vals=dict(real=math.cos(angle),imag=math.sin(angle))
        if i==3:vals=dict(carriage_mark=c[0]+math.exp(-.23*t),mirror_range=c[0]+c[1]*t)
        if i==4:vals=dict(polls=polls,sensors=len(records),debit=c[3]-left-(.012*len(records) if rule=='free_readout' else 0.))
        for k,v in vals.items():yield name(*c),k,v,.01
