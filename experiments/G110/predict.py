from util import *
from analytic import ground
import sys
out=Path(sys.argv[1]); J=hopping();U=attractions()
bench=next(r for r in read('T45_calibration.csv') if r['material']=='B')
unit=float(next(r for r in read('T46_calibration.csv') if r['N']=='9')['unit_inspection_survival'])
stamps=next(r for r in read('G92_standards.csv') if r['material']=='A');standard=int(stamps['returned'])-int(stamps['emitted'])
assert standard==6
def source_prob(exposure):
    if abs(exposure-1)<1e-13:return unit
    k=np.pi*np.arange(1,10)/10
    return abs(np.dot(np.sin(k)**2/5,np.exp(2j*J*exposure*np.cos(k))))**2
rows=[]
for mode,a,jscale,uscale in [('reference',1,1,1),('optical',1.5,1,1),('uniform',1.5,2/3,2/3),('selective',1.5,2/3,1)]:
    if jscale==uscale:
        gap=float(bench['gap'])*uscale; vis=float(bench['initial_contrast'])
    else:
        ea,va=ground(32,J*jscale,U['A']*uscale); eb,vb=ground(32,J*jscale,U['B']*uscale)
        gap=eb-ea+.4*uscale;vis=np.vdot(va,vb).real
    for tiles in [1,2]:
        tau=tiles*a;p=source_prob(jscale*tau)
        for n in [1,2,4,8]:
            f=vis*np.exp(-1j*gap*n*tau)
            rows.append(dict(case=f'{mode}:{tiles}:{n}',stamp_A=standard*tau*n,p_x=(1+f.real)/2,p_y=(1+f.imag)/2,no_click=p**n,first_at_n=(1-p)*p**(n-1)))
save(out,'forecast.csv',rows)
