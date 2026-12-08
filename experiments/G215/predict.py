"""Analytic endpoint junctions, Gauss-Legendre quadrature and forward RK4."""
from common import *
import numpy as np
from scipy.special import roots_legendre
GX,GW=roots_legendre(32)
def integrate(fn,l,h):
    if h<=l:return 0.
    return (h-l)/2*sum(w*fn((l+h)/2+(h-l)*x/2) for x,w in zip(GX,GW))

def curve(u,late=False):
    t=max(0.,min(1.,u/D))
    if late:t=max(0.,2*t-1)
    return t*t*(3-2*t)

def massdrop(E):
    return math.sqrt(f(M0,A))*E+E*E/(2*A)

def rods(m,lo,hi):
    def ant(r):
        return math.sqrt(r*(r-2*m))+2*m*math.log(math.sqrt(r)+math.sqrt(r-2*m))
    return ant(hi)-ant(lo)

def echo(m,lo,hi):
    return 2*math.sqrt(f(m,hi))*(hi-lo+2*m*math.log((hi-2*m)/(lo-2*m)))

def pendulum(T,order):
    return complex(math.cos(order*T),math.sin(order*T))

def readout(typ,b,e,bond,heat,model):
    dm=massdrop(e) if model!='frozen' else 0.
    start=M0;end=M0-dm
    ext=MEXT+(dm if model=='inject' else 0.)
    def m(u):return M0-dm*curve(u,model=='late')
    def integ(fn,l,h): 
        points=sorted({l,h,*[x for x in (0.,.5*D,D) if l<x<h]})
        return sum(integrate(fn,u,v) for u,v in zip(points,points[1:]))
    out={}
    if typ=='T150':
        for r in SITES:
            t=integ(lambda u:math.sqrt(f(m(u),r)),0,D)
            base=D*math.sqrt(f(start,r))
            for label,k in [('spring',7.),('doublet',15.)]:
                diff=pendulum(t,k)-pendulum(base,k)
                out[f'r{r}/{label}']=diff
            out[f'r{r}/signed_interval']=t-base
    elif typ=='T151':
        for r in SITES:
            for frac in (.35,.85):
                u=D*frac
                ratio=lambda v:math.sqrt(f(m(v),r)/f(m(v),b))
                out[f'r{r}/freq{frac}']=ratio(u)-ratio(-1)
            for launch in (-1.35,-.40):
                # Outgoing ray returning from the mirror has constant u. Integrate u(r) inward.
                def grad(r,u):return -2/f(m(u),r)
                n=400;h=(r-b)/n;R=b;u=launch
                for j in range(n):
                    a=grad(R,u);k=grad(R+h/2,u+h*a/2);c=grad(R+h/2,u+h*k/2);d=grad(R+h,u+h*c)
                    u+=h*(a+2*k+2*c+d)/6;R+=h
                rt=integ(lambda t:math.sqrt(f(m(t),b)),launch,u)
                out[f'r{r}/echo{launch}']=rt-echo(start,r,b)
    elif typ=='G213':
        for r in SITES:
            out[f'r{r}/rod']=0. if model=='flat_rod' else rods(end,r,b)-rods(start,r,b)
            out[f'r{r}/radar']= (2*(rods(end,r,b)-rods(start,r,b)) if model=='double_rod' else echo(end,r,b)-echo(start,r,b))
    else:
        delta=lambda r:r*(math.sqrt(f(end,r))-math.sqrt(f(start,r)))
        rec=delta(b)
        out={'source_proper_loss':delta(A),'absorber_proper_gain':rec,'bond_gain':bond*rec,'heat_gain':heat*rec,
             'annular_energy_flux':dm,'exterior_mass_change':ext-MEXT,
             'emitter_minus_receiver_proper':delta(A)-rec,
             'exterior_radial_tide':2*(ext-MEXT)/4**3}
        for r in (1.4,2.75):
            out[f'r{r}/radial_tide']=2*((end-start) if r<b else (ext-MEXT))/r**3
        # Receiver synchronization for first (outgoing) null front uses pre-pulse stationary slices.
        flight=b-A+2*start*math.log((b-2*start)/(A-2*start))
        out['front_arrival']=math.sqrt(f(start,b))*flight if model!='instant' else 0.
    return out

def pulsar():
    x=json.loads(Path('timing-inputs.json').read_text())
    P=x['period_d']*86400;e=x['eccentricity'];ts=x['solar_time_s'];n=2*math.pi/P
    w=math.radians(x['advance_deg_per_year'])/(365.25*86400)
    M=(w*(1-e*e)/(3*n**(5/3)))**1.5/ts
    K=x['einstein_delay_s']*M**(4/3)*n**(1/3)/(e*ts**(2/3))
    companion=(math.sqrt(M*M+4*K)-M)/2;primary=M-companion
    form=(1+73*e*e/24+37*e**4/96)/(1-e*e)**3.5
    p=-192*math.pi/5*(ts*n)**(5/3)*primary*companion/M**(1/3)*form
    return {'total_mass_solar':M,'pulsar_mass_solar':primary,'companion_mass_solar':companion,
            'pbdot_1e12':p*1e12,'shapiro_range_us':companion*ts*1e6,
            'shapiro_shape':x['x_s']*n**(2/3)*M**(2/3)/(ts**(1/3)*companion)}
def main():
    k=Path('experiment.txt').read_text().strip()
    if k=='G215':
        o=pulsar()
        write('predictions.csv',[dict(layout='PSR',model=label,obs=q,real=(0. if label=='no_radiation' and q=='pbdot_1e12' else v),imag=0.) for label in ('GR','no_radiation') for q,v in o.items()])
        return
    e,bond,heat=transfer()
    rules={'T150':['closed','frozen','late'],'T151':['closed','frozen','late'],'G213':['closed','frozen','flat_rod','double_rod'],'G214':['closed','frozen','inject','instant']}[k]
    rows=[]
    for name,b in LAYOUTS.items():
        for rule in rules:
            for key,z in readout(k,b,e,bond,heat,rule).items():
                z=complex(z);rows.append(dict(layout=name,model=rule,obs=key,real=z.real,imag=z.imag))
    write('predictions.csv',rows)
if __name__=='__main__':main()
