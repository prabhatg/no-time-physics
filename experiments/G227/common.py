import csv,json,math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import roots_legendre
FULL=2*math.pi
SHORT=dict(a=.95,s=1.60,b=2.55,m=.145,M=.20,q=4,D=1.,jr=[1.2,1.47])
RADII={'inside':(1.12,1.18),'between':(1.86,1.96)}
CASES={'flint':dict(a=.99,s=1.63,b=2.73,m=.158,M=.221,q=5,D=1.23,planes=[2.12,1.91],arms=[1.26,1.98]),
       'mica':dict(a=1.08,s=1.91,b=3.34,m=.208,M=.287,q=7,D=1.52,planes=[2.40,2.16],arms=[1.37,2.22])}
E_METER=2e-5;E_CLOCK=1.2e-4;OMEGA=48.
WEIGHTS={'spread':(.02,.28,.16,.04,.04,.16,.28,.02),'central':(0,.02,.08,.40,.40,.08,.02,0)}
GRID=roots_legendre(20)
def nodes(which):
 return WEIGHTS['central' if which=='central' else 'spread']
def shape(t,kind='spread'):
 if t<=0:return 0.
 if t>=1:return 1.
 z=t*8;i=int(z);j=z-i;w=nodes(kind)
 return sum(w[:i])+w[i]*(j+(.9*math.sin(FULL*j)/FULL if kind=='alias' else 0.))
def integ(fun,a,b,nodes_=()):
 if b==a:return 0.
 cuts=[a]+sorted(t for t in nodes_ if a<t<b)+[b]
 X,W=GRID
 return sum((v-u)*.5*sum(w*fun((v+u)/2+(v-u)*.5*x) for x,w in zip(X,W)) for u,v in zip(cuts,cuts[1:]))
def f(m,r):return 1-2*m/r
def N(m,r):return math.sqrt(f(m,r))
def drop(k,q,s):return k*q*N(s['m'],s['a'])+(k*q)**2/(2*s['a'])
def arm(m,l,h):
 def hfun(r):return math.sqrt(r*(r-2*m))+2*m*math.log(math.sqrt(r)+math.sqrt(r-2*m))
 return hfun(h)-hfun(l)
def S(m,pair):
 l,h=pair
 return (m/l**2/N(m,l)-m/h**2/N(m,h))/arm(m,l,h)
def diff(m):
 l,h=SHORT['jr'];return N(m,l)-N(m,h)
def frac(shape_value,k):
 if k==0:return shape_value
 m=SHORT['m'];dm=drop(k,SHORT['q'],SHORT);d=diff(m)+shape_value*(diff(m-dm)-diff(m))
 l,h=SHORT['jr'];R=l/h
 xx=(d+math.sqrt(R*d*d+(1-R)**2))/(1-R)
 return (m-l*(1-xx*xx)/2)/dm
def clock(k,kind,u,D=1.):
 d=drop(k,4,SHORT);scale=OMEGA*(diff(SHORT['m']-d)-diff(SHORT['m']))
 return scale*integ(lambda t:shape(t/D,kind),0,u,[D*j/8 for j in range(9)])
def write(p,rows):
 with open(p,'w',newline='') as h:
  rows=list(rows);o=csv.writer(h,lineterminator='\n');o.writerow(rows[0].keys())
  for r in rows:o.writerow(format(v,'.13g') if isinstance(v,(float,np.floating)) else v for v in r.values())
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def dump(p,x):Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def fitfile():return json.loads(Path('source-tomography.json').read_text())['fit']
