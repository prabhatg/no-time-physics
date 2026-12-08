"""Reconstruct B59 clocks from spatial counts by quadratic interpolation and signed exterior residence."""
import argparse
import cmath
import json
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from residence import read,write

TAU=2*math.pi
def time(r):return TAU*(int(r['ref_turns'])+int(r['ref_subtick'])/4096)
def key(r):return r['layout'],r['world'],int(r['launch_id'])
def grouped(rec):
    groups=defaultdict(list)
    for r in rec:groups[key(r)].append(r)
    return groups
def gravity(rows):
    """Integrate chronological exterior inventory, separating stored and thermal material."""
    T=math.pi;bins=sorted({0,T,2*T}.union(time(r) for r in rows if time(r)<2*T))
    impulse=clock=gross=0.;net=defaultdict(float);outside=set()
    for r in sorted(rows,key=time):
        sign=int(r['direction']);p=r['packet_id'];energy=float(r['energy'])
        assert abs(float(r['signed_energy'])-sign*energy)<1e-12
        if sign==1:
            assert p not in outside
            outside.add(p)
        else:
            assert p in outside
            outside.remove(p)
        net[r['species']]+=sign*energy;gross+=energy
    for l,h in zip(bins,bins[1:]):
        inv=sum(float(r['signed_energy']) for r in rows if time(r)<=l+1e-12)
        assert inv>=-1e-12
        clock+=inv*(h-l)
        tri=lambda t:t if t<T else 2*T-t
        impulse+=inv*(h-l)*(tri(l)+tri(h))/2
    return net['stored'],net['heat'],gross,clock,impulse

def fit_models(directory):
    short=json.loads((directory/'short-rotations.json').read_text())
    A=[];a=[];B=[];b=[]
    for r in short:
        x=r['rod'];A.append([1,x])
        a.append(math.atan2(r['spring_im'],r['spring_re'])/r['reference_phase'])
        B.append([1]+[x*x*(m==r['material']) for m in 'ABC'])
        b.append(math.atan2(r['doublet_im'],r['doublet_re'])/r['reference_phase'])
    return np.linalg.lstsq(A,a,rcond=None)[0],np.linalg.lstsq(B,b,rcond=None)[0]

def moments(tape,cal,stop):
    I=J=0.;tri={0.:0.,math.pi:0.,TAU:0.}
    for j in sorted(set(int(r['segment']) for r in tape)):
        seg=sorted([r for r in tape if int(r['segment'])==j],key=time)
        x=[(int(r['encoder_count'])-cal['pickup']['zero_count'])/cal['pickup']['counts_per_rod'] for r in seg]
        q=np.array([time(r) for r in seg]);t0=q[0];h=q[-1]-t0
        if h<=0 or t0>=stop:continue
        unique,ix=np.unique((q-t0)/h,return_index=True)
        poly=Polynomial.fit(unique,np.array(x)[ix],len(ix)-1).convert()
        xmax=(min(stop,q[-1])-t0)/h
        I+=poly.integ()(xmax)*h;J+=(poly*poly).integ()(xmax)*h
        for t in tri:
            if t0-1e-12<=t<=min(stop-1e-12,q[-1])+1e-13:tri[t]=poly((t-t0)/h)
    return I,J,tri[0]-2*tri[math.pi]+tri[TAU]

def main():
    p=argparse.ArgumentParser();p.add_argument('experiment',type=Path);p.add_argument('output',type=Path);a=p.parse_args();d=a.experiment
    c=json.loads((d/'piston-short.json').read_text());(r0,r1),B=fit_models(d)
    tape=grouped(read(d/'piston-records.csv'));packets=grouped([r for r in read(d/'crossings.csv') if r['side']=='radius'])
    terminals=grouped(read(d/'terminal.csv'));weights=grouped(read(d/'launches.csv'));truth=grouped(read(d/'outcome-readings.csv'))
    summaries=[];slices=[];signals=defaultdict(lambda:[0.,0.,0j,0.,0.,0.])
    for k,events in sorted(weights.items()):
        layout,world,j=k;R={'cinder':2.4,'opal':2.95}[layout]
        s,h,gross,exposure,coupling=gravity(packets[k]);pulse=-90*c['source']['g227_kappa']/R**2*coupling
        claimed=sum(float(r['energy']) for r in terminals[k]);slices.append(dict(layout=layout,world=world,launch_id=j,
                     released=claimed,gross_radius=gross,net_stored=s,net_heat=h,exposure_until_laser=exposure,source_atom=pulse))
        readings={r['outcome']:r for r in truth[k]};wtotal=0
        for ev in events:
            lab=ev['outcome'];r=readings[lab];mat='ABC'.index(r['material']);t=time(ev);I,J,mirror=moments(tape[k],c,t)
            phase=pulse+.85*mirror;w=float(ev['outcome_weight']);wtotal+=w
            aa=cmath.exp(1j*(r0*t+r1*I));bb=cmath.exp(1j*(B[0]*t+B[1+mat]*J))
            observed=lambda name:complex(float(r[name+'_re']),float(r[name+'_im']))
            errs=[abs(aa-observed('rotor')),abs(bb-observed('doublet')),abs(cmath.exp(1j*phase)-observed('atom'))]
            summaries.append(dict(layout=layout,world=world,launch_id=j,outcome=lab,weight=w,rotor_error=errs[0],
                                  doublet_error=errs[1],atom_error=errs[2],passed_reunion=int(max(errs)<.01)))
            acc=signals[layout,world];acc[0]+=w;acc[1]+=w*phase;acc[2]+=w*cmath.exp(1j*phase)
            acc[3]+=w*(lab=='timeout');acc[4]+=w*int(ev['missed_visits']);acc[5]+=w*float(ev['detector_work'])
        assert abs(wtotal-float(events[0]['launch_weight']))<1e-11
    write(a.output/'piston-checks.csv',summaries);write(a.output/'crossing-checks.csv',slices)
    out=[]
    for (layout,world),(mass,phi,z,timeout,miss,work) in sorted(signals.items()):
        assert abs(mass-1)<1e-11
        out.append(dict(layout=layout,world=world,launch_mass=mass,phase=phi,real=z.real,imag=z.imag,visibility=abs(z),
                        timeout=timeout,missed_visits=miss,work=work))
    write(a.output/'atom-checks.csv',out)
if __name__=='__main__':main()
