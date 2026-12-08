"""Sparse pure-state circuit with reversible modular counters and a spectator record."""
from base import *
from collections import defaultdict
import numpy as np
def collect(out):
    c=config();t42=read('T42_channel.csv');routes=read('G106_routes.csv')[1:]; rows=[];ledger=[];vals={}
    for entry in t42:
        cut=float(entry['cut_pi']);src=entry['source']
        if cut not in c['cuts'] or src not in c['phase_labels']:continue
        q=float(entry['received'])
        dm=np.array([[float(entry['p0']),float(entry['Re01'])+1j*float(entry['Im01'])],[float(entry['Re01'])-1j*float(entry['Im01']),float(entry['p1'])]])
        ev,U=np.linalg.eigh(dm);initial={(b,0,0,0,m):U[b,m]*math.sqrt(max(0,float(ev[m]))) for m in range(2) for b in range(2)}
        def move(psi,key,step):
            new={}
            for state,v in psi.items():
                b,a,e,k,m=state
                if key=='clock':a=(a+step[b])%32
                if key=='echo':e=(e+step[b])%32
                if key=='copy':k=(k+a*step[b])%32
                new[b,a,e,k,m]=v
            return new
        lengths={s:[int(r[key])-int(r['emitted']) for r in routes] for s,key in [('clock','clock_reunion'),('echo','echo_reunion')]}
        def count(psi,key,sign):
            for stamp in range(max(lengths[key])):
                psi=move(psi,key,[sign*int(stamp<n) for n in lengths[key]])
            return psi
        for mode in c['modes']:
            psi=dict(initial)
            if mode!='unrecorded':
                psi=count(count(psi,'clock',1),'echo',1)
                if mode in ['copy_then_erase','uncompute_copy_and_both']:psi=move(psi,'copy',[1,1])
                if mode=='uncompute_copy_and_both':psi=move(psi,'copy',[-1,-1])
                if mode in ['erase_clock','erase_both','copy_then_erase','uncompute_copy_and_both']:psi=count(psi,'clock',-1)
                if mode in ['erase_echo','erase_both','copy_then_erase','uncompute_copy_and_both']:psi=count(psi,'echo',-1)
            for ph in c['phase_scan']:
                fringe=defaultdict(lambda:np.zeros(2,complex))
                for (b,a,e,k,m),v in psi.items():fringe[a,e,k,m][b]+=v
                amplitudes=np.array(list(fringe.values()))
                plus=np.sum(abs(amplitudes@np.array([1,np.exp(-1j*ph*math.pi)])/math.sqrt(2))**2)
                minus=np.sum(abs(amplitudes@np.array([1,-np.exp(-1j*ph*math.pi)])/math.sqrt(2))**2)
                name=f'{cut:g}_{src}_{mode}_{ph:g}';vals[name]=plus
                blanks=[sum(abs(v)**2 for key,v in psi.items() if key[i]==0) for i in [1,2,3]]
                rows+=record(name,bright=plus,dark=minus,no_receipt=1-q,clock_blank_received=blanks[0],echo_blank_received=blanks[1],copy_blank_received=blanks[2])
            for (label,a,e,k,m),v in psi.items():ledger.append(dict(cut_pi=cut,source=src,operation=mode,label=label,clock=a,echo=e,copy=k,environment=m,weight=float(abs(v)**2)))
    value=lambda op,ph=0:vals[f'1_plus_{op}_{ph}']
    check(out,rows,[('single copy destroys return',value('erase_both')-value('copy_then_erase'),'>=',.3),('joint uncompute',abs(value('uncompute_copy_and_both')-value('unrecorded')),'<=',1e-10),('one eraser fringe',abs(value('erase_clock')-value('erase_clock',1)),'<=',1e-10)])
    write(out,'counter_memory.csv',ledger)
    figure(out,'Which timing memories must be unwritten?','Bright receiver probability per launch at zero analyzer phase',[(k,value(k)) for k in c['modes']])
if __name__=='__main__': collect(sys.argv[1])
