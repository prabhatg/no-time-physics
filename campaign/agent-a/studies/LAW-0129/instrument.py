"""Observation accounting, sign calibration and contact shifts. Exploratory."""
from law import *
import csv
def run():
    # Terminal report reads an oriented marker of the completed branch.
    # Finite independent load, balanced signs, no feedback after the readout.
    with open('closed.csv') as f:raw=list(csv.DictReader(f))
    rows=[]
    for v in raw:
        if int(v['cut'])!=64:continue
        p=float(v['P3'])
        for fail,loss,error in [(0,0,0),(.1,.2,.05)]:
            ready=(1-fail)*p
            bins=[fail,(1-fail)*(1-p),ready*loss,ready*(1-loss)*(1-error),ready*(1-loss)*error]
            check(sum(bins),1)
            rows.append(dict(g=v['g'],offset=v['offset'],t=v['t'],fail=fail,**dict(zip('failed incomplete missing correct incorrect'.split(),bins))))
    save('readout',rows)
    # No absolute phase recovery from a periodic readout. Vary independent reference scales.
    rows=[]
    for bias1,bias2 in [(0,0),(.01,0),(.01,.01)]:
        for t in (.125,.5,1,2):
            u=6*t*bias1;v=6*t*bias2
            rows.append(dict(first=bias1,second=bias2,t=t,firstResidual=u,secondResidual=v,difference=u-v))
    save('drift',rows)
    # Opposite flux and opposite geometric test on the two charge signs
    for n in range(-8,9):
        for m in (1,-1):
            check((n+2*m)**2+2*(-n+m)**2-3*n*n,6)
    print('observation partitions, reference bias and signed work pass')
if __name__=='__main__':run()
