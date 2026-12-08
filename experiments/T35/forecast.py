import argparse,math
from pathlib import Path
from common import ROOT,ANGLES,read,write


def forecast(out):
    out.mkdir(exist_ok=True,parents=True)
    cal=read(ROOT/'G97_material_calibration.csv')[0]
    k,c,s=[float(cal[x]) for x in ('kappa','c','s')]
    pickup=read(ROOT/'G98_pickup_calibration.csv')[0]
    gain=float(pickup['fit_gain']);offset=float(pickup['fit_offset'])
    predictions=[]
    for r in read(ROOT/'G98_field_samples.csv'):
        phi=(float(r['raw_pickup'])-offset)/gain
        ds=float(r['dt'])*float(r['h'])*(float(r['E_right'])-float(r['E_top']))
        for mode in ('snapshot','two_slice'):
            w=phi if mode=='snapshot' else phi-ds
            for q in (-1,0,1):
                for a,d in ANGLES.items():
                    def bright(phase):return c**4+s**4+2*c*c*s*s*math.cos(phase-d)
                    predictions.append(dict(sample=r['sample'],mode=mode,q=q,analyzer=a,decoded_flux=phi,
                        action_flux_units=w,phase_radians=q*k*w,bright=bright(q*k*w),
                        snapshot_rival=bright(q*k*phi),unsigned_rival=bright(abs(q)*k*w)))
    write(out/'forecast.csv',predictions)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT);forecast(p.parse_args().out)
