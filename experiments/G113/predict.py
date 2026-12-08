from util import *
from fractions import Fraction as F
def bench():
    obs=rows(ROOT/'G92_standards.csv'); clocks={}
    for r in obs:clocks[r['material']]=F(int(r['returned'])-int(r['emitted']),2*int(r['standard_length']))
    beta=F(casefile()['calibration_velocity'])
    # One localized launch pair to two independently moving ideal clock stations.
    gamma=F(41,40); launch=F(16); end_lab=launch/(1-beta); received=end_lab/gamma
    return clocks,received/launch
def run(out):
    c,k=bench(); cfg=casefile()
    save(out,'wire_calibration.csv',[dict(relative_speed=cfg['calibration_velocity'],emitted_gap=16,received_gap=format(float(16*k),'.12g'),K=str(k),A_ticks=int(c['A']),B_ticks=int(c['B']))])
    records=[]
    for label,n,d,sg in cfg['cases']:
        ratio=k**(n*sg)
        records.append(dict(case=label,ratio=float(ratio),A_recv_gap=float(c['A']*cfg['pulse_gap']*ratio),B_recv_gap=float(c['B']*cfg['pulse_gap']*ratio)))
    save(out,'forecast.csv',records)
if __name__=='__main__':run(sys.argv[1])
