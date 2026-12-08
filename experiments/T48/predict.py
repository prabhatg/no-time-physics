"""Trigonometric flavor forecasts with a frozen single-bin match."""
from common import read,load,write
import math,sys
def run(out):
    h=next(r for r in read('T28_calibration.csv') if r['material']=='H')
    angle=math.atan2(float(h['sin']),float(h['cos']));lam=float(read('G101_calibration.csv')[0]['cos'])
    phase=2*angle; contrast=math.sin(2*angle)**2
    ideal=contrast*(1-math.cos(2*phase))/2
    fit=contrast*(1-lam**2*math.cos(2*phase))/2
    survival_gain=math.sqrt(fit/ideal)
    write(out,'calibration.csv',[dict(mixing_angle=angle,phase_per_front=phase,lambda_environment=lam,appearance_at_two=fit,uniform_survival_per_front=survival_gain)])
    rows=[]
    for model in load()['models']:
        for echo in [0,1]:
            for n in load()['echo_fronts'] if echo else load()['fronts']:
                contrast_loss=lam**n if model=='dephase' else 1.
                survival=survival_gain**n if model=='loss' else 1.
                # H fixture is maximally mixed in the mass basis; a refocusing X preserves its flavor readout.
                beta=contrast*(1-contrast_loss*math.cos(phase*(0 if echo else n)))/2
                purity=1-contrast*(1-contrast_loss**2)/2
                rows.append(dict(model=model,echo=str(echo),n=str(n),A=survival*(1-beta),B=survival*beta,missing=1-survival,conditional_B=beta,purity=purity))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
