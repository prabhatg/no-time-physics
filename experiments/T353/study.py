from suiteio import *
from beam import cases,readbeam
KEY=Path('kind.txt').read_text().strip()
def comparison(ports,dw):
    y,f=readbeam(KEY,ports,dw,'fixed')
    if KEY=='tag': # keep the population dynamics exact and use efficiency-blind average
        # tag schedules contain free precession only. Each sign is initially equally populated.
        alt=float(np.mean([np.sin((1.05+sg*dw)*ports[0][0]) for sg in (-1,1)]))
    else: alt=readbeam(KEY,ports,dw,'renewed' if KEY=='material' else 'markov')[0]
    return y,alt
def forecast():
    writecsv('forecast.csv',['case','candidate','competitor'],[(n,*comparison(p,d)) for n,p,d in cases(KEY)])
def score():
    regs=read_forecasts(); rr=[]; raw=[]
    for n,p,d in cases(KEY):
        a,b=regs[n]; y,f=readbeam(KEY,p,d,'fixed',True)
        split=[s2 for t,x,z,r in p for s2 in ((t/2,x,z,0),(t/2,x,z,r))]
        ref=abs(y-readbeam(KEY,split,d,'fixed',True)[0])
        check=abs(y-readbeam(KEY,p,d,'fixed')[0])
        # At zero spectral spread, fixed and refreshed energy labels are identical.
        sym=abs(readbeam(KEY,p,0.,'fixed',True)[0]-readbeam(KEY,p,0.,'renewed',True)[0])
        if KEY!='tag': f=.89
        rr.append([n,y,a,b,a-y,b-y,ref,sym,check,f,1-f,f*y])
        for s in [-1,1]:
            for i,(t,x,z,k) in enumerate(p):
                raw.append([n,i+1,s,1.05+s*d,1.05/(1.05+s*d),x,z,t,k, (.94 if s>0 else .41) if KEY=='tag' else .89])
    finish(rr,raw,['case','pulse','energy_branch','vac_frequency','energy_over_E0','x_drive','z_medium','duration','flip_after','efficiency'],'probability' if KEY=='material' else 'polarization')
if __name__=='__main__': {'forecast':forecast,'score':score}[sys.argv[1]]()
