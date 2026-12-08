"""Closed-form first-order matter-wave action along the four free light-pulse Mach–Zehnder path segments."""
import argparse
import json
import math
from pathlib import Path
from independent import read,write

def average_potential(x,v,T,source,b,mu):
    # Integral of -mu/sqrt((x+vt-s)^2+b^2) with respect to time.
    if v==0:return -mu*T/math.hypot(x-source,b)
    return -mu*(math.asinh((x+v*T-source)/b)-math.asinh((x-source)/b))/v
def prepare(fit,design,dest):
    cal=read(fit)[0];d=json.loads(design.read_text())
    rows=[]
    hbar=d['h']/(2*math.pi);m=d['atom_mass'];dk=4*math.pi/d['wavelength'];kick=dk*hbar/m
    for c in d['cases']:
        t=c['T'];x=c['x0'];v=c['v0']
        for law,eta in [('universal',0),('selective',.35)]:
            for source,key in [('meter','estimate'),('force_control','high_balance_estimate')]:
                mu=4*float(cal[key])*d['energy_fraction']*d['R0']*d['c']**2
                def action(x0,rate):return average_potential(x0,rate,t,c['s'],c['b'],mu)
                top=action(x,v+kick)+action(x+(v+kick)*t,v)
                bottom=action(x,v)+action(x+v*t,v+kick)
                ang=-(1+eta)*m/hbar*(top-bottom)
                rows.append(dict(site=c['name'],response=law,source=source,gravitational_mu=mu,
                                 first_order_action=ang,bright=(1+math.cos(ang))/2,fringe_re=math.cos(ang),fringe_im=math.sin(ang)))
    write(dest,rows)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('fit',type=Path);ap.add_argument('design',type=Path);ap.add_argument('output',type=Path)
    a=ap.parse_args();prepare(a.fit,a.design,a.output)
