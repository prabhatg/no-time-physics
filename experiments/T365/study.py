from suiteio import *
from finite import cases,observable
KEY=Path('kind.txt').read_text().strip()
COMP={'clock':'renew','field':'renew','sign':'no-phase-tag','bell':'erase-bath','connected':'local-products'}[KEY]
def forecast():
    writecsv('forecast.csv',['case','candidate','competitor'],[(n,observable(KEY,q,p,'exact'),observable(KEY,q,p,COMP)) for n,q,p in cases(KEY)])
def score():
    regs=read_forecasts(); rr=[]; raw=[]
    for n,q,p in cases(KEY):
        a,b=regs[n]; y=observable(KEY,q,p,'exact',True)
        # Subdivide each exchange without inserting an additional phase tag.
        split=[v for k,s,h in q for v in [(k,s/2,h),(k,s/2,0.)]]
        ref=abs(y-observable(KEY,split,p,'exact',True))
        # Adding 2π to a local z rotation gives a common minus sign, invisible in rho.
        sym=abs(y-observable(KEY,[(k,s,h+2*np.pi) for k,s,h in q],p,'exact',True))
        check=abs(y-observable(KEY,q,p,'exact'))
        rr.append([n,y,a,b,a-y,b-y,ref,sym,check,.89,.11,.89*y])
        for i,(cell,scale,ang) in enumerate(q): raw.append([n,i+1,cell,p,scale,ang])
    finish(rr,raw,['case','event','material_mode','initial_bath','exposure_multiplier','phase_tag_rad'],'model energy' if KEY=='field' else 'connected probability' if KEY=='connected' else 'polarization')
if __name__=='__main__': {'forecast':forecast,'score':score}[sys.argv[1]]()
