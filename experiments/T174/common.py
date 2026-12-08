"""Public construction settings. The prediction coordinate is an encoder angle in radians."""
import csv,json,math,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
TAU=2*math.pi
END=2*TAU
T=math.pi
G=roots_legendre(12)
CASES={'cinder':dict(R=2.4,dx=.31,wall=.56,back=.78,width=.22,drivewidth=.40,L=1.72,tag_speed=1.0),
       'opal':dict(R=2.95,dx=.54,wall=.83,back=.98,width=.49,drivewidth=.66,L=2.31,tag_speed=.81)}
WEIGHTS=(.12,.18,.20,.16,.19,.15)
MAT=('A','B','C','A','B','C')
TEETH=((),(0,),(0,1),(1,2),(0,2),(0,1,2))
WORLDS=('both','stored_only')
def ref(q):
 n=int(round(q*4096/TAU));return dict(ref_turns=n//4096,ref_subtick=n%4096)
def angle(r):return TAU*(int(r['ref_turns'])+int(r['ref_subtick'])/4096)
def base(layout,world,j):return dict(layout=layout,world=world,launch_id=j,material=MAT[j],launch_weight=WEIGHTS[j])
def speed(j,h,species,s):return s['tag_speed']*((.90 if species=='stored' else .64)+.04*((j+h)%3))
def mode(j,h,species):return 1 if j==1 else ((j+h+(species=='heat'))%4)
def packets(s,j,world,cal):
 for h in TEETH[j]:
  for typ in ('stored','heat'):
   energy=cal['source'][typ+'_fraction']
   for p in (0,1):
    yield dict(id=f'{j}-{h}-{typ[0]}{p}',species=typ,e=energy/2,start=(.28,1.47,2.83)[h]+.045*(j%3)+p*s['width'],
               v=speed(j,h,typ,s),mode=mode(j,h,typ),mobile=(world!='stored_only' or typ!='heat'))
def write(p,rows):
 rows=list(rows)
 with open(p,'w',newline='') as h:
  w=csv.writer(h,lineterminator='\n');w.writerow(rows[0].keys())
  for row in rows:w.writerow(format(float(v),'.13g') if isinstance(v,(float,np.floating)) else v for v in row.values())
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def calib():return json.loads(Path('piston-short.json').read_text())
def push(z):return complex(math.cos(z),math.sin(z))
def keyevent(key,p,n,sign,side,q):
 return dict(key,packet_id=p['id'],species=p['species'],passage=n,direction=sign,energy=p['e'],signed_energy=sign*p['e'],side=side,**ref(q))
def encoder(x,cal):
 return int(round(cal['pickup']['zero_count']+cal['pickup']['counts_per_rod']*x))
def phase_points(l,h):return [(h+l)/2+(h-l)*.5*x for x in G[0]]
def area(fn,l,h):return .5*(h-l)*sum(w*fn(t) for w,t in zip(G[1],phase_points(l,h)))
