"""Work-to-geometry conversion check via rationalized lapse jumps and independent quadratures."""
import argparse
import cmath
import json
import math
from pathlib import Path
from scipy.integrate import quad
from predict import save

def measurements(source,unit):
    a=1.;m=.18;mext=.24;duration=.9
    e=unit*(source['store_before_quanta']-source['store_after_quanta'])
    retained=source['bond_after_quanta']-source['bond_before_quanta']
    lost=source['heat_received_quanta'];assert retained+lost==e/unit
    def lapse(mass,rad):return math.sqrt(1-2*mass/rad)
    # Take the observed local change in the inner-face lapse as primitive.
    new_lapse=lapse(m,a)+e/a
    final=a*(1-new_lapse**2)/2
    assert .06<final<m<mext and a>2*mext
    dm=m-final
    def rate(v,r):
        pulse=(v/duration)**2*(3-2*v/duration)
        return lapse(m-dm*pulse,r)
    out={}
    for name,b in [('near',2.3),('far',3.2)]:
        source_sum=lapse(m,a)+lapse(final,a)
        rec=e*source_sum/(lapse(m,b)+lapse(final,b))
        assert rec<e
        v={'source_proper_loss':e,'absorber_proper_gain':rec,'bond_gain':rec*retained/(lost+retained),
           'heat_gain':rec*lost/(lost+retained),'annular_energy_flux':dm,'exterior_mass_change':0.,
           'exterior_radial_tide':0.,'front_arrival':lapse(m,b)*quad(lambda r:1/lapse(m,r)**2,a,b)[0]}
        for r in (1.4,2.75):v[f'r{r}/radial_tide']=-2*dm/r**3 if r<b else 0.
        out['G214',name]=v
        clocks={};distance={};freq={}
        for r in (1.25,1.70):
            lapse0=lapse(m,r)
            # Subtract before integrating; retain the absolute initial complex clock phase.
            dt=quad(lambda u:rate(u,r)-lapse0,0,duration,epsabs=1e-14)[0]
            clocks[f'r{r}/signed_interval']=dt
            for clock,k in [('spring',7.),('doublet',15.)]:
                clocks[f'r{r}/{clock}']=cmath.exp(1j*k*lapse0*duration)*(cmath.exp(1j*k*dt)-1)
            distance[f'r{r}/rod']=quad(lambda x:1/lapse(final,x)-1/lapse(m,x),r,b)[0]
            distance[f'r{r}/radar']=quad(lambda x:2*(lapse(final,b)/lapse(final,x)**2-lapse(m,b)/lapse(m,x)**2),r,b)[0]
            for u in (.35,.85):
                freq[f'r{r}/freq{u}']=rate(duration*u,r)/rate(duration*u,b)-lapse(m,r)/lapse(m,b)
        out['T150',name]=clocks;out['G213',name]=distance;out['T151',name]=freq
    return out
def run(source,out):
    s=json.loads(source.read_text())['strong_contact']
    left,right=(measurements(s,k) for k in (.006,.012))
    rows=[]
    for (exp,name),vals in left.items():
        for q,z in vals.items():
            w=right[exp,name][q]
            rows.append(dict(experiment=exp,layout=name,observable=q,proper_energy_unit=.006,
                             real=complex(z).real,imag=complex(z).imag,alternative_unit=.012,
                             alt_real=complex(w).real,alt_imag=complex(w).imag,
                             half_separation=abs(w-z)/2))
    save(out,rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('short',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();run(a.short,a.output)
