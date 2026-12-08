from util import *
from fractions import Fraction as F
def run(out):
    cal=float(rows(ROOT/'T33_calibration.csv')[0]['fitted_alpha']); k=float(F(rows(ROOT/'G113_wire.csv')[0]['K']))
    f={r['material']:cal*float(r['signed_gap_over_E0']) for r in rows(ROOT/'T33_mechanical.csv') if r['axis']=='Z'}
    data=[]
    for route,h,sign in casefile()['routes']:
        for m,w in f.items():
            data.append(dict(route=route,material=m,rest=w,received=w/(k**(h*sign)),A_only_rival=(w/k**3 if m=='A' else w),both_drift_rival=w/k**3))
    save(out,'forecast.csv',data);save(out,'lines.csv',[dict(material=m,omega=w,unit='radians/source_tick') for m,w in f.items()])
if __name__=='__main__':run(sys.argv[1])
