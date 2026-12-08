"""Readout bins and probability-weighted moments shared by forecast and readout."""
from collections import defaultdict
from functools import lru_cache
import math
import numpy as np
from tables import decode,word

def init_clocks():
    v=np.zeros(12);v[[0,1,3,6]]=1.
    return v

def update_matrix(M,R):
    f=np.zeros((12,12));f[0,0]=1;f[1:3,1:3]=M;f[3:6,3:6]=R;f[6:,6:]=np.kron(M,R)
    return f

def quadratures(v):
    m=v[1]-1j*v[2];b=v[3]+1j*v[4];cross=v[6:12].reshape(2,3)
    # conj(M) B=(x+i v)(Bx+i By)
    return (m,b,cross[0,0]-cross[1,1]+1j*(cross[0,1]+cross[1,0]))

def entropy(vals):return -sum(v*math.log(v) for v in vals if v>0)
def run(exp,eng,case,d,model):
    s0=decode(case['initial']);b0=int(case['bits'],2);edges=tuple(case['edges'])
    clocked=exp in ('T147','T148');gate=exp=='T148';mode=model
    v=init_clocks() if clocked else np.ones(1)
    current={(s0,b0):v};num=len(v);active_matrices={};readouts={};raw=[]
    totals=np.zeros(12);captured=np.zeros(num);aperture=np.zeros(num);held_ledger=0.
    # Totals track pump in/out, heat, full/empty failures, wrong address,
    # terminal opportunities, latch count, detector work, ideal external work, heat in/out.
    for i in range(1,d['ticks']+1):
        new=defaultdict(lambda:np.zeros(num));hit=np.zeros(num);step=np.zeros(12);ap=0.
        pump=d['pump'].get(str(i),-1)
        for (s,b),mass in current.items():
            for prob,t,bt,w,q,hi,lo,wrong,home,fire,draw,ext in eng.transitions(s,b,edges,pump,mode,gate):
                z=prob*mass
                if clocked:
                    key=(t,bt)
                    if key not in active_matrices:active_matrices[key]=update_matrix(*eng.clock(t,bt))
                    z=active_matrices[key]@z
                step+=z[0]*np.array([max(w,0),max(-w,0),q,hi,lo,wrong,home,fire,draw,ext,max(q,0),max(-q,0)])
                if fire:
                    hit+=z;held_ledger+=z[0]*(bt.bit_count()-sum(x*y for x,y in zip(t,t[1:])))
                else:new[t,bt]+=z
        current=new;totals+=step;captured+=hit;live=sum(current.values(),np.zeros(num));full=live+captured
        assert abs(full[0]-1)<5e-13
        conserved=sum(m[0]*(b.bit_count()-sum(x*y for x,y in zip(s,s[1:]))) for (s,b),m in current.items())+held_ledger
        residual=conserved-(b0.bit_count()-sum(x*y for x,y in zip(s0,s0[1:]))+totals[0]-totals[1]-totals[8])
        assert abs(residual)<1e-11
        if exp=='T147' and i>=d['ticks']-1:aperture+=live/2
        if clocked:
            selected=hit if gate else live
            m,g,j=quadratures(selected)
            raw.append(dict(kind='tick',step=i,word='',bits='',mass=selected[0],live=live[0],mechanical_x=m.real,mechanical_y=m.imag,
                            spin_x=g.real,spin_y=g.imag,joint_x=j.real,joint_y=j.imag,pump_in=step[0],pump_out=step[1],heat=step[2],
                            high_block=step[3],low_block=step[4],address_miss=step[5],arrivals=step[6],detections=step[7],latch_work=step[8],external_help=step[9],ledger_residual=residual))
            if gate:
                readouts['capture@'+str(i)]=hit[0]
                if hit[0]>0:
                    for key,z0 in zip(('osc','spin','joint'),quadratures(hit/hit[0])):readouts[key+'@'+str(i)]=z0
        elif exp=='G212':
            raw.append(dict(kind='tick',step=i,word='',bits='',mass='',pump_in=step[0],pump_out=step[1],heat=step[2],
                            high_block=step[3],low_block=step[4],address_miss=step[5],heat_in=step[10],heat_out=step[11],ledger_residual=residual))
    if exp=='T147':
        for b,vv in (('last',live),('two_sample',aperture)):
            for k,z in zip(('osc','spin','joint'),quadratures(vv)):readouts[b+'_'+k]=z
    if gate:
        readouts['timeout']=live[0]
        for k,z in zip(('osc','spin','joint'),quadratures(captured/captured[0])):readouts['pooled_'+k]=z
        for j,k in [(0,'pump_in'),(1,'pump_out'),(2,'bath_heat'),(3,'high_block'),(4,'low_block'),(5,'address_miss'),(6,'terminal_arrivals'),(7,'captures'),(8,'battery_draw'),(9,'external_help')]:
            readouts[k]=totals[j]
        readouts['missed_visits']=totals[6]-totals[7]
    if exp=='G212':
        P=defaultdict(float);X=defaultdict(float);U=defaultdict(float)
        for (s,b),m in current.items():
            p=m[0];P[b]+=p;X[s]+=p;U[b.bit_count()]+=p
            raw.append(dict(kind='final',step=d['ticks'],word=word(s),bits=format(b,'02b'),mass=p,pump_in='',pump_out='',heat='',high_block='',low_block='',address_miss='',heat_in='',heat_out='',ledger_residual=''))
        for j,k in [(0,'pump_in'),(1,'pump_out'),(2,'bath_heat'),(3,'high_block'),(4,'low_block'),(5,'address_miss'),(10,'heat_in'),(11,'heat_out')]:readouts[k]=totals[j]
        mean=sum(u*p for u,p in U.items());S=entropy(m[0] for m in current.values())
        readouts.update(final_U=mean,variance_U=sum(p*(u-mean)**2 for u,p in U.items()),joint_entropy=S,
                        battery_entropy=entropy(P.values()),material_battery_information=entropy(P.values())+entropy(X.values())-S)
    return readouts,raw,current

def material(exp,eng,current,d,world,model):
    vals=defaultdict(float);raw=[]
    for (s,b),m in current.items():
        p=m[0];l0=eng.length_data(s,world,model,0.)[0];L,W,C=eng.length_data(s,world,model,d['load'])
        if exp=='T149':
            w,x,z=eng.clock_specs(s,b);data={'absolute_osc_omega':w,'absolute_spin_gap':np.hypot(x,z),'echo':eng.echo(s),'rod':l0}
        else:
            data={'rod_zero':l0,'rod_loaded':L,'extension':L-l0,'work_to_load':W,'tangent_compliance':C}
        for k,v in data.items():vals[k]+=p*v
        raw.append(dict(kind='state',word=word(s),bits=format(b,'02b'),mass=p,**data))
    return vals,raw
