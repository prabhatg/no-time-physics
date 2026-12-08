"""Audit every B52 terminal directly from its flux, finite bank, pad and original-launch mass."""
import argparse
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from independent import read,write

def verify(exps,out):
    report=[]
    for exp in ('T155','T156','G218','G219','G220'):
        directory=exps/exp
        totals=defaultdict(lambda:defaultdict(float));counts=defaultdict(int)
        with gzip.open(directory/'fine.csv.gz','rt') as f:
            for row in csv.DictReader(f):
                g=row['graph'];v=row['variant'];terminal=row['terminal'];ch=int(row['channel'])
                key=(g,row['plate'],v,row['world']);p=float(row['mass']);bank=float(row['bank'])
                E=tuple(int(u) for u in row['link_flux'].split(','));e=float(row['field_energy']);start=float(row['initial_total'])
                weights=(1,3,2,1,2) if g=='double' else (3,1,2,1,3,2)
                split=len(E)-3;assert split in (2,3) and len(E)==len(weights)
                j=0 if ch<split else 1 if ch<len(E)-1 else 2
                at={'home':0,'mid':1,'far':2,'blocked':j,'lost_plus':(j+1)%3,'lost_minus':(j+1)%3}[terminal]
                g0=sum(E[:split]);g1=sum(E[split:-1]);g2=E[-1]
                assert all((a-int(i==at)+int(i==0))%5==0 for i,a in enumerate((g0-g2,g1-g0,g2-g1)))
                measured=sum(a*x*x/2 for a,x in zip(weights,E))
                assert bank>=0 and bank<=(6 if exp=='G218' and v=='lean' else 12.5) and e==measured and e+bank==start and p>=0
                T=totals[key];counts[key]+=1
                T['total']+=p;T[terminal]+=p;T['home_yield']+=p*(terminal=='home')
                T['nonhome_pad_yield']+=p*(terminal in ('mid','far'))
                if exp=='G218':
                    w=(1 if v=='lean' else 5)-bank
                    for who in ['all',terminal if terminal in ('home','blocked') else 'nonhome_pad']:
                        for name,x in [('bank',bank),('field',e),('work',w),('supplied',max(0,w)),('recovered',max(0,-w)),('initial_field',e-w)]:T[who+'_'+name]+=p*x
        primary={(r['graph'],r['plate'],r['variant'],r['world'],r['reading']):float(r['real']) for r in read(directory/'observations.csv')}
        for key,T in totals.items():
            assert abs(T['total']-1)<2e-8
            diff=0.;checked=0
            for name in ('mid_mass','far_mass','blocked','lost_plus','lost_minus','home_yield','nonhome_pad_yield',*(x for x in T if x.startswith(('all_','blocked_','nonhome_pad_','home_')) and not x.endswith('yield'))):
                tag=name.replace('_mass','') if name in ('mid_mass','far_mass') else name
                if (*key,name) in primary:
                    diff=max(diff,abs(T[tag]-primary[*key,name]));checked+=1
            assert diff<2e-8
            report.append(dict(experiment=exp,graph=key[0],plate=key[1],variant=key[2],world=key[3],terminal_rows=counts[key],charge_energy_valid=1,
                               original_total=T['total'],blocked=T['blocked'],home=T['home'],scalar_checks=checked,maximum_error=diff))
    write(out,report)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();verify(a.experiments,a.output)
