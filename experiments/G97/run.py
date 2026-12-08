import argparse,cmath,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from model import ROOT,GAUGES,ANGLES,read,save,chi,transport


def main(out,ref):
    out.mkdir(exist_ok=True,parents=True)
    predictions={(r['case'],r['gauge'],r['analyzer']):r for r in read(ref/'forecast.csv')}
    records=[];checks=[];seen={};k=float(read(ref/'material_calibration.csv')[0]['kappa'])
    def check(case,test,val,op,tol):
        checks.append(dict(case=case,test=test,value=val,relation=op,threshold=tol,**{'pass':int(val<tol if op=='lt' else val>tol)}))
    for r in read(ROOT/'cases.csv'):
        name=r['case']; f=list(map(float,r['cells'].split()));w=len(f)
        for g in GAUGES:
            for an,d in ANGLES.items():
                a,b,p,q=transport(f,g,d)
                key=name,g,an;fore=predictions[key]
                records.append(dict(case=name,gauge=g,analyzer=an,port0=p,port1=q,
                                    arm1_real=a.real,arm1_imag=a.imag,arm2_real=b.real,arm2_imag=b.imag))
                check(name+'/'+g+'/'+an,'ports',max(abs(p-float(fore['bright'])),abs(q-float(fore['dark']))),'lt',1e-12)
                check(name+'/'+g+'/'+an,'normalization',abs(p+q-1),'lt',1e-12)
                if g=='changed':
                    a0,b0,p0,_=seen[name,'base',an]
                    phase=cmath.exp(1j*k*chi(w,1,g))
                    check(name+'/'+an,'gauge',max(abs(a-a0*phase),abs(b-b0*phase),abs(p-p0)),'lt',1e-12)
                seen[key]=(a,b,p,q)
    for name,an,nom in (('positive','sin',.858678),('negative','sin',.141322),('tandem','cos',.681179)):
        check(name,'fixed_value',abs(seen[name,'base',an][2]-nom),'lt',2e-6)
    check('cancel','flat_null',max(abs(seen['flat','base',a][2]-seen['cancel','base',a][2]) for a in ANGLES),'lt',1e-12)
    key='negative','base','sin';check('negative','unsigned_rival',abs(seen[key][2]-float(predictions[key]['unsigned_rival'])),'gt',.6)
    v=max(abs(float(r['open_rival'])-float(predictions[(r['case'],'base',r['analyzer'])]['open_rival'])) for r in predictions.values())
    check('rephasing','open_rival_shift',v,'gt',.2)
    save(out/'observations.csv',records);save(out/'checks.csv',checks)
    fig,ax=plt.subplots(figsize=(6.8,3.3),layout='constrained')
    labels=[r['case'] for r in read(ROOT/'cases.csv')];pos=list(range(len(labels)))
    for i,(an,color) in enumerate(zip(ANGLES,('#297480','#a04f2a'))):
        ax.bar([x+(i-.5)*.35 for x in pos],[seen[n,'base',an][2] for n in labels],.35,color=color,label=an+' analyzer')
    ax.set(xticks=pos,xticklabels=labels,ylim=(0,1.07),ylabel='Probability per launch',title='Charged-loop recombination')
    ax.legend();plt.rcParams['svg.hashsalt']='G97';fig.savefig(out/'figure.svg',metadata={'Date':None});plt.close(fig)
    print(sum(r['pass'] for r in checks),'/',len(checks))
    if not all(r['pass'] for r in checks):raise RuntimeError('see scored frozen misses')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=ROOT)
    a=p.parse_args();main(a.out,a.reference)
