# Agent B: with A's unchanged flow.py, scan H_inf/m finely at three scalaron masses and record the abundance swing.
# If the abundance is an interference between two comparable pieces, its maximum over a band of u (the envelope)
# is fixed by m while the value at any one u is a phase.
import sys
sys.path.insert(0,'.')
import flow
from flow import *
import numpy as np
for mm in map(float,sys.argv[1:]):
    Cs=[];us=np.round(np.arange(0.044,0.0645,0.0005),5)
    for u in us:
        flow.H0=u*mm*1e-12
        E,_,s=flow.run('scan',m=mm,seed=1e-4,step=.4,mode=0)
        Cs.append(E['end'][11])
    Cs=np.array(Cs); roots=int(np.sum(np.diff(np.sign(Cs-1))!=0))
    print('m %.1f meV: C min %.3g max %.3g median %.3g, fraction of u with 0.5<C<2: %.2f, target crossings: %d'%(mm,Cs.min(),Cs.max(),np.median(Cs),np.mean((Cs>.5)&(Cs<2)),roots),flush=True)
    print('   C by u:',' '.join('%.3f:%.2f'%(u,c) for u,c in zip(us,Cs)),flush=True)
