import json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from io_study import ROOT,read,write,checking
def main(out):
    cfg=json.loads((ROOT/'inputs.json').read_text())
    alpha=float(read(out/'calibration.csv')[0]['fitted_alpha']);mech=read(out/'mechanical.csv')
    traits={(r['material'],r['axis']):float(r['signed_gap_over_E0']) for r in mech}
    ticks=float(mech[0]['fronts_per_tick'])
    pred={(r['case'],r['model']):r for r in read(out/'forecast.csv')}
    basis={'X':np.array([[1,1],[1,-1]],complex)/np.sqrt(2),'Y':np.array([[1,1j],[1,-1j]],complex)/np.sqrt(2),'Z':np.eye(2)}
    rows=[];est=[];rivals=[];checks=[];lookup={}
    for case,material,initial,word in cfg['cases']:
        outcomes=[]
        for offset in (0,1.3):
            psi=basis[initial][0].copy()
            for axis,n in word:
                energy=cfg['mechanical_gaps'][material][axis]*(1 if n>0 else -1)
                H=np.eye(2,dtype=complex)*(cfg['offsets'][material]+offset)
                if axis=='X':H[0,1]=H[1,0]=energy/2
                else:H[0,0]+=energy/2;H[1,1]-=energy/2
                psi=expm(-1j*H*abs(n)/(ticks*cfg['action_unit_hbar']))@psi
            one={}
            for axis,vecs in basis.items():
                probs=abs(vecs.conj()@psi)**2
                one[axis+'plus'],one[axis+'minus']=probs
                checking(checks,case+f' analyzer norm {axis} {offset}',abs(sum(probs)-1),1e-10)
            outcomes.append(one)
        m,changed=outcomes;lookup[case]=m
        checking(checks,case+' energy origin',max(abs(m[k]-changed[k]) for k in m),1e-10)
        rows.append(dict(case=case,material=material,**m))
        for model in ('shared','wrong_B','ignore_order'):
            e=max(abs(m[k]-float(pred[case,model][k])) for k in m)
            rivals.append(dict(case=case,model=model,max_probability_error=e))
            if model=='shared':checking(checks,case+' predicted 6 outputs',e,1e-10)
            if model=='wrong_B' and material=='A':checking(checks,case+' rival A fit',e,1e-10)
        if len(word)==1:
            axis,n=word[0];angle=np.arctan2((1 if axis=='Z' else -1)*(m['Yplus']-m['Yminus']),
                                (m['Xplus']-m['Xminus']) if axis=='Z' else (m['Zplus']-m['Zminus']))
            action=traits[material,axis]*n/ticks;f=angle/action
            est.append(dict(case=case,mechanical_action=action,observed_radians=angle,alpha_inferred=f,ratio_to_A=f/alpha))
            checking(checks,case+' independent reduced action ratio',abs(f/alpha-1),1e-9)
    for c in ('A_reverse','B_undriven'):
        axis='X' if c=='A_reverse' else 'Z';checking(checks,c+' positive reference state',abs(1-lookup[c][axis+'plus']),1e-10)
    checking(checks,'wrong action sensitivity',max(r['max_probability_error'] for r in rivals if r['model']=='wrong_B'),.05,'>')
    checking(checks,'vanishing signed-action loop',next(r['max_probability_error'] for r in rivals if r['model']=='ignore_order' and r['case']=='B_commutator'),.05,'>')
    checking(checks,'same signed totals different order',max(abs(lookup['B_ZX'][k]-lookup['B_XZ'][k]) for k in lookup['B_ZX']),.05,'>')
    for n,r in [('measurements',rows),('action_ratios',est),('rivals',rivals),('checks',checks)]:write(out,n+'.csv',r)
    print(f'{sum(r["pass"] for r in checks)}/{len(checks)} passed')
if __name__=='__main__':main(Path(sys.argv[1]))
