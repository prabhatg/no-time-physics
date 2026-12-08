"""Closed two-qubit correlator at calibrated common analyzer axes."""
from common import read,table,inputs
import math,sys

def populations():
    rows=read('T32_source_ledger.csv')
    output={}
    for case in dict.fromkeys(r['case'] for r in rows):
        group=[r for r in rows if r['case']==case]
        donor=max(group,key=lambda r:float(r['energy_before']))
        output[case]=float(donor['energy_after'])/sum(float(r['energy_after']) for r in group)
    return output

def forecast():
    ps=populations(); p0=ps['normal']; c0=2*math.sqrt(p0*(1-p0)); n=math.hypot(1,c0)
    theta=float(next(r['theta_fit'] for r in read('T28_calibration.csv') if r['material']=='B'))
    overlaps={'marked':0.,'coherent':1.,'partial':math.cos(2*theta)}
    rows=[]
    for case,p in ps.items():
        for tag in inputs()['tags']:
            for a,(ax,az) in enumerate([(0,1),(1,0)]):
                for b,bx in enumerate([c0/n,-c0/n]):
                    bz=1/n
                    e=az*bz+ax*bx*(2*math.sqrt(p*(1-p))*overlaps[tag])
                    for s in [-1,1]:
                        for t in [-1,1]:
                            prob=(1+s*az*(2*p-1)+t*bz*(2*p-1)+s*t*e)/4
                            rows.append(dict(case=case,tag=tag,a=a,b=b,s=s,t=t,pair=format(prob,'.14g')))
    return rows
if __name__=='__main__': table(sys.argv[1],'forecast.csv',forecast())
