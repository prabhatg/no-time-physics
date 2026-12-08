"""Bright/dark mediator solution and local signed analyzer expectation."""
from base import *
def plan():
    c=config();bench=read('calibration.csv');g,h=[(float(r['upper'])-float(r['lower']))/2 for r in bench]; w=math.hypot(g,h)
    rr=[r for r in read('T32_source_ledger.csv') if r['case']=='normal'];p=float(rr[0]['energy_after'])/sum(float(r['energy_after']) for r in rr)
    out=[]
    for cut in c['cuts_pi']:
        t=cut*math.pi;cs=math.cos(w*t); a=(h*h+g*g*cs)/w**2; b=g*math.sin(w*t)/w; d=g*h*(cs-1)/w**2
        for phase,sign in zip(c['phases'],[1,-1,0,0]):
            re=d*d*math.sqrt(p*(1-p))*sign
            out+=record(f'{cut:g}_{phase}',S=a*a,M=b*b,R=d*d,R0=p*d*d,R1=(1-p)*d*d,Re01=re,Rplus=d*d/2+re,
               source_kin=c['Ks']*(b*b+d*d),receiver_kin=c['Kr']*d*d,internal_S=c['epsilon']*a*a,
               internal_M=(c['epsilon']-c['Ks'])*b*b,internal_R=(c['epsilon']-c['Ks']-c['Kr'])*d*d,
               momentum=0,interaction=0,total=c['epsilon'])
    out+=record('return',source_probability=1,work_first=0,work_last=0)
    out+=record('real_SM',interaction=g,total=c['epsilon']+g,work_first=-2*g,work_last=2*g,return_fidelity=1)
    return out
if __name__=='__main__':write(sys.argv[1],'forecast.csv',plan())
