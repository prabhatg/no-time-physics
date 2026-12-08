"""Infer dwell wraps from quantized supports, then propagate spin, oscillator and test atom."""
import argparse
import json
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from residence import read,write

def calibrate(root):
    d=json.loads((root/'design.json').read_text());z=defaultdict(dict)
    for r in read(root/'pilot.csv'):z[r['pair']][int(r['order'])]=r
    speeds=[];weights=[];deposits=[];heats=[]
    for negpos in z.values():
        def velocity(r):return (float(r['arrival_mark'])-float(r['launch_mark']))/float(r['flight'])
        n,p=negpos[-1],negpos[1]
        speeds.append((velocity(p)-velocity(n))/2)
        weights.append(float(p['offered_work']));deposits.append(float(p['stored_dump']));heats.append(float(p['heat_dump']))
    chi=2*math.pi/(d['pilot_m']*d['grating_d']*np.mean(speeds));w=np.array(weights)
    return d,chi,w@deposits/(w@w),w@heats/(w@w)

def unfold(row,d):
    omega=d['witness_omega'];twopi=2*math.pi
    angle=math.atan2(float(row['osc_y']),float(row['osc_x']))%twopi
    if int(row['end_stop']):raise ValueError('Clipped translation gives no finite upper wrap bound')
    est=(int(row['end_tick'])-int(row['start_tick']))*d['encoder_pitch']/d['encoder_v']
    err=d['encoder_pitch']/d['encoder_v']+1e-5/omega
    cand=[(angle+n*twopi)/omega for n in range(max(0,math.floor((omega*(est-err)-angle)/twopi)),math.ceil((omega*(est+err)-angle)/twopi)+1)]
    ok=[t for t in cand if max(0,est-err)<=t<=est+err]
    assert len(ok)==1,(row,ok)
    return ok[0],round((ok[0]*omega-angle)/twopi),est,err

def propagate(cfg,ts,model,g,chi):
    a,b=cfg['boundaries'][model];m,M,k,K,dam=(cfg[n] for n in ('m','M','k','K','damp'))
    e=h=IE=0.;y=np.array([0.,0.,0.,0.,1.,0.,0.,0.,0.,0.]);w0=cfg['clock_w']
    offered=reflected=primary=thermal=spill=heat_exported=0.
    half=0
    for j,(off,dt) in enumerate(zip(cfg['orders'],ts)):
        if j==3:half=y[6]
        if off>=0:
            offered+=off
            take=min(g*off,cfg['capacity']-e);reflected+=g*off-take;e+=take;h+=(1-g)*off
        else:
            amount=min(-off,e);primary+=cfg['recovery']*amount;e-=amount;h+=(1-cfg['recovery'])*amount
            hot=min(h,cfg['aux_fraction']*(-off-amount-cfg['aux_allowance']*off))
            thermal+=cfg['aux_recovery']*hot;heat_exported+=(1-cfg['aux_recovery'])*hot;h-=hot
        above=max(0,h-cfg['heat_capacity']);spill+=above;heat_exported+=above;h-=above
        e0,h0=e,h
        def rhs(t,y):
            x,X,v,V,q,p,z,u,work,fric=y
            gap=e0*math.exp(-a*t);heat=h0*math.exp(-b*t);force=.83*gap-.49*heat
            omega=w0*(1+.13*gap+.025*(x-X))
            return [v,V,(force-k*(x-X))/m,(-force+k*(x-X)-K*X-dam*V)/M,
                    p,-omega**2*q,u,.43*gap-.37*heat+.18*(x-X),force*(v-V),dam*V**2]
        y=solve_ivp(rhs,(0,dt),y,method='DOP853',rtol=1e-11,atol=1e-13).y[:,-1]
        e=e0*math.exp(-a*dt);h=h0*math.exp(-b*dt);IE+=(e0-e)/a;heat_exported+=e0-e+h0-h
    osc=complex(y[4],-y[5]/w0);osc/=abs(osc)
    spin=complex(np.exp(1j*(cfg['spin_w']*sum(ts)+chi*IE)))
    assert abs(offered-(reflected+primary+thermal+heat_exported+e+h))<1e-11
    return dict(total_dwell=sum(ts),gap_action=IE,mechanical_x=osc.real,mechanical_y=osc.imag,
                spin_x=spin.real,spin_y=spin.imag,phase0=cfg['atom_k']*(y[6]-2*half),
                phase_minus=cfg['atom_k']*(y[6]-2*half)+cfg['tag']*chi*IE,
                phase_plus=cfg['atom_k']*(y[6]-2*half)-cfg['tag']*chi*IE,
                reflected=reflected,primary_return=primary,thermal_return=thermal,spill=spill,heat_exported=heat_exported,
                stored_gap=e,stored_heat=h,servo_work=y[8],mount_heat=y[9])
def main():
    p=argparse.ArgumentParser();p.add_argument('experiment',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    cfg,chi,g,h=calibrate(a.experiment)
    times=defaultdict(list);enc=[]
    for r in read(a.experiment/'local-records.csv'):
        case=r['case'];t,n,est,err=unfold(r,cfg);times[case].append(t)
        enc.append(dict(case=case,contact=int(r['contact']),true_interval_estimate=t,whole_wraps=n,rod_estimate=est,rod_interval_radius=err))
    write(a.output/'elapsed-branches.csv',enc)
    rows=[]
    for case,dt in times.items():
        for boundary in cfg['boundaries']:
            rows.append(dict(case=case,boundary=boundary,action_calibration=chi,stored_fraction=g,heat_fraction=h,**propagate(cfg,dt,boundary,g,chi)))
    write(a.output/'material-forecast.csv',rows)
if __name__=='__main__':main()
