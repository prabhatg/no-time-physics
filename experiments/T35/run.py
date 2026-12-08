import argparse,cmath
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from common import ROOT,ANGLES,read,write

EDGES={'bottom':((0,0),(1,0)),'right':((1,0),(1,1)),'top':((0,1),(1,1)),'left':((0,0),(0,1))}


def chi(where,t):
    x,y=where
    return .31*x-.47*y+.55*x*t-.26*y*t+.23*t


def circuit(row,mode,q,delta,changed,omit_time):
    cal=read(ROOT/'G97_material_calibration.csv')[0]
    c,s,k=(float(cal[a]) for a in ('c','s','kappa'))
    earlier={'bottom':float(row['flux']),'right':0.,'top':0.,'left':0.}
    later={edge:earlier[edge]-float(row['dt'])*float(row['h'])*float(row['E_'+edge])
           for edge in EDGES}
    curl=later['bottom']+later['right']-later['top']-later['left']
    later_slice=int(mode=='two_slice')
    def link(edge,t):
        val=(later if t else earlier)[edge]
        start,end=EDGES[edge]
        if changed:val+=chi(end,t)-chi(start,t)
        return cmath.exp(1j*q*k*val)
    def wait(corner):
        jump=chi(corner,1)-chi(corner,0) if changed and later_slice and not omit_time else 0.
        return cmath.exp(1j*q*k*jump)
    first=c*link('bottom',0)*wait((1,0))*link('right',later_slice)
    second=-1j*s*link('left',0)*wait((0,1))*link('top',later_slice)
    shifted=second*cmath.exp(1j*delta)
    x,y=c*first+1j*s*shifted,1j*s*first+c*shifted
    return abs(x)**2,abs(y)**2,first,second,curl


def main(out,ref):
    out.mkdir(exist_ok=True,parents=True)
    preds={(r['sample'],r['mode'],int(r['q']),r['analyzer']):r for r in read(ref/'forecast.csv')}
    obs=[];checks=[];found={};nontime=[];rival1=[];rival2=[]
    def check(case,test,v,op,lim):
        checks.append(dict(case=case,test=test,value=v,relation=op,threshold=lim,**{'pass':int(v<lim if op=='lt' else v>lim)}))
    samples=read(ROOT/'G98_field_samples.csv')
    for r in samples:
        name=r['sample']
        for mode in ('snapshot','two_slice'):
            for q in (-1,0,1):
                for an,d in ANGLES.items():
                    key=name,mode,q,an
                    f=preds[key]
                    basic=None
                    for gauge in ('base','changed'):
                        p,dark,a,b,curl=circuit(r,mode,q,d,gauge=='changed',False)
                        obs.append(dict(sample=name,mode=mode,q=q,analyzer=an,gauge=gauge,port0=p,port1=dark,
                            arm1_real=a.real,arm1_imag=a.imag,arm2_real=b.real,arm2_imag=b.imag,curl_next=curl))
                        case=f"{name}/{mode}/{q}/{an}/{gauge}"
                        check(case,'joint_probability',abs(p-float(f['bright'])),'lt',2e-12)
                        check(case,'normalization',abs(p+dark-1),'lt',2e-12)
                        check(case,'faraday',abs(curl-float(r['flux_next'])),'lt',2e-12)
                        if gauge=='base':
                            basic=p;found[key]=p
                            if mode=='two_slice':
                                rival1.append(abs(p-float(f['snapshot_rival'])))
                                rival2.append(abs(p-float(f['unsigned_rival'])))
                        else:
                            check(case,'gauge',abs(p-basic),'lt',2e-12)
                            if mode=='two_slice':
                                bad,*_=circuit(r,mode,q,d,True,True)
                                nontime.append(abs(bad-basic))
                        if q==0 or name=='outside':
                            check(case,'null',abs(p-(1 if an=='cos' else .5)),'lt',2e-12)
    for group,arr,lim in (('frozen_snapshot',rival1,.04),('unsigned_charge',rival2,.4),('omitted_time_link',nontime,.05)):
        check('competitors',group,max(arr),'gt',lim)
    for n,neg in (('pos_neighbor','neg_neighbor'),('pos_center_late','neg_center_late')):
        for mode in ('snapshot','two_slice'):
            for analyzer in ANGLES:
                check(n+'/'+mode,'charge_and_source_reversal_'+analyzer,
                      abs(found[n,mode,1,analyzer]-found[neg,mode,-1,analyzer]),'lt',2e-12)
            check(n+'/'+mode,'charge_cos_even',abs(found[n,mode,-1,'cos']-found[n,mode,1,'cos']),'lt',2e-12)
            check(n+'/'+mode,'charge_sin_complement',abs(found[n,mode,1,'sin']+found[n,mode,-1,'sin']-1),'lt',2e-12)
    for name,q,target in (('pos_neighbor',1,.5499167083),('neg_neighbor',1,.4500832917),
                          ('pos_center_late',1,.2602872307),('pos_center_late',-1,.7397127693)):
        check(name,'frozen_signed_'+str(q),abs(found[name,'two_slice',q,'sin']-target),'lt',1e-8)
    write(out/'observations.csv',obs);write(out/'checks.csv',checks)
    fig,ax=plt.subplots(figsize=(7,3.3),layout='constrained')
    ns=[r['sample'] for r in samples]
    for i,(mode,q,legend,color) in enumerate((('snapshot',1,'Snapshot +q','#8a9a54'),('two_slice',1,'Two slices +q','#207580'),
                                             ('two_slice',-1,'Two slices −q','#bc6132'))):
        ax.bar([j+(i-1)*.24 for j in range(len(ns))],[found[n,mode,q,'sin'] for n in ns],.24,label=legend,color=color)
    ax.set(xticks=range(len(ns)),xticklabels=['+ neighbor','− neighbor','+ center','− center','outside'],
           ylim=(0,1),ylabel='Sine-analyzer bright probability',title='Charge and source reversal on the G98 field')
    ax.legend(fontsize=8);plt.rcParams['svg.hashsalt']='T35';fig.savefig(out/'figure.svg',metadata={'Date':None});plt.close(fig)
    print(sum(r['pass'] for r in checks),'/',len(checks))
    if not all(r['pass'] for r in checks):raise RuntimeError('check frozen misses')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=ROOT)
    a=p.parse_args();main(a.out,a.reference)
