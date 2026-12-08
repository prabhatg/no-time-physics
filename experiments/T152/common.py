"""Dimensionless geometrized conventions. Every length scale is supplied."""
import csv, json, math, hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre

SHORT=dict(a=.90,b=1.75,m=.112,core=.044,exterior=.158,lo=1.055,hi=1.145)
SIG=.0015
N=64
# Detector planes are ordered in decreasing areal radius.
CASES={
 'pearl':dict(a=1.04,b=2.55,m=.171,core=.052,exterior=.231,planes=[1.55,1.38],D=1.16,packets=[.38,.62],q=4),
 'amber':dict(a=.98,b=3.05,m=.198,core=.058,exterior=.267,planes=[1.78,1.53],D=1.43,packets=[.72,.28],q=8)}
SPEEDS=[.44,.64,.78]
STARTS=[-1.45,-.85,-.35]
WEIGHTS=[.25,.5,.25]
MASS_PROBE=1e-7
QDET=1e-8
GATES=[.40,2.65,5.60,10.6]
KINDS=['T152','T153','T154','G216','G217']
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def write(p, rows):
 with open(p,'w',newline='') as f:
  rows=list(rows);w=csv.writer(f,lineterminator='\n');w.writerow(rows[0].keys())
  for r in rows:w.writerow(format(v,'.12g') if isinstance(v,(float,np.floating)) else v for v in r.values())
def dump(p,data):
 Path(p).write_text(json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+'\n')
def f(m,r):return 1-2*m/r
def drop(k,q,s):return k*q*math.sqrt(f(s['m'],s['a']))+(k*q)**2/(2*s['a'])
def S(m,s):
 l,h=s['lo'],s['hi']
 def acc(r):return m/(r*r*math.sqrt(f(m,r)))
 arm=quad(lambda r:1/math.sqrt(f(m,r)),l,h)[0]
 return (acc(l)-acc(h))/arm
def fraction(s,u,alt='matched'):
 t=np.clip(u/s['D'],0.,1.)
 def curve(v):
  x=min(1.,max(0.,float(v)));return x*x*(3-2*x)
 if alt=='delayed':return curve((t-.48)/.52)
 p,q=s['packets'];return p*curve(t/.36)+q*curve((t-.55)/.45)
def mass(s,k,u,alt='matched'):
 return s['m']-drop(k,s['q'],s)*fraction(s,u,alt)
def propensity(v,plane):
 # A finite charge budget permits one attempt at each detector plane. Local inertia sets trigger probability.
 return [.025+.94*v**4,.90-.81*v**3][plane]
def ticks(g):return complex(math.cos(g),math.sin(g))
