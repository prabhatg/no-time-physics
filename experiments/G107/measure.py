"""Explicit no-click state propagated between monitored right-end contacts."""
from base import *
import numpy as np
from scipy.linalg import expm
def evaluate(out):
    c=config();dt=c['dt'];bench=read('T42_calibration.csv');g,h=[(float(k['upper'])-float(k['lower']))/2 for k in bench]
    rows=[];checks=[];summary=[];values={};fixtures=[]
    for L in c['lengths']:
        n=L+1;links=[]
        for i in range(L):
            H=np.zeros((n,n));H[i,i+1]=H[i+1,i]=[g,h][i%2];links.append(H)
        for model in c['protocols']:
            unit=[expm(-1j*dt*sum(links))] if model=='continuous' else [expm(-1j*dt*sum((m for j,m in enumerate(links) if j%2==offset),np.zeros((n,n)))) for offset in ((0,1) if model=='odd_first' else (1,0))]
            ket=np.eye(n,dtype=complex)[:,0];sink=0.;bins=[]
            empty=np.zeros(n,complex)
            for t in range(1,c['steps']+1):
                gate=unit[(t-1)%len(unit)];ket=gate@ket;empty=gate@empty
                hit=float(abs(ket[-1])**2);ket[-1]=0;sink+=hit;bins.append(hit);norm=float(np.real(ket.conj()@ket))
                rows+=record(f'{L}_{model}_{t}',first_hit=hit,surviving=norm)
                checks.append((f'probability ledger {L} {model} {t}',abs(sink+norm-1),'<=',1e-11))
            values[L,model]=bins
            checks.append((f'empty source {L} {model}',float(np.linalg.norm(empty)),'<=',1e-15))
            if model=='continuous' and L<=4:checks.append((f'nonzero first bin {L}',bins[0],'>=',1e-15))
            if model!='continuous':
                earliest=L+int(model=='even_first')
                checks.append((f'early circuit dark {L} {model}',max(bins[:earliest-1]),'<=',1e-30))
                checks.append((f'first permitted {L} {model}',bins[earliest-1],'>=',1e-15))
            for threshold in c['thresholds']:summary.append(dict(links=L,model=model,threshold=threshold,first_bin_above=next((i for i,x in enumerate(bins,1) if x>=threshold),-1)))
    for coupling in [g,h]:
        H=np.array([[0.,coupling],[coupling,0]]);p=abs(expm(-1j*dt*H)[1,0])**2
        checks.append((f'single active bond {coupling}',abs(p-math.sin(coupling*dt)**2),'<=',1e-12))
    check(out,rows,checks);write(out,'thresholds.csv',summary)
    figure(out,'Earliest detector bin for a four-link chain','First bin with probability at least the stated threshold; −1 means absent in ten',[(f"{r['model']}, {r['threshold']:.0e}",float(r['first_bin_above'])) for r in summary if r['links']==4])
if __name__=='__main__':evaluate(sys.argv[1])
