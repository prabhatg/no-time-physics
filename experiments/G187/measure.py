"""Reference evaluator: joint forward stepping of the finite pointer, port and launch.
Operands never include a forecast. The held settings are read only at this stage.
"""
from pathlib import Path
import numpy as np
from common import cases,load,write_csv,format_row
import apparatus as A

def observe(route,n,det,retention):
    arrivals={}
    for r,p,z in A.micro_paths(n,retention):
        arrivals[r]=arrivals.get(r,np.zeros(4,complex))+p*z
    N=A.N
    # Unobserved paths with the same arrival may be summed by linearity.
    prob=np.array([arrivals.get(r,np.zeros(4))[0].real for r in range(N+1)])
    out=np.zeros((N,4));phase=np.zeros((N,3),complex);lost=np.zeros((N,2));ledger=np.zeros((N,8))
    for r,packet in arrivals.items():
        # Cell 4 means unarmed. Port 3 means in transit on the serial link.
        # Components are mass, three phase moments, and joint entry-count moment.
        v=np.zeros((5,4,5),complex)
        v[4,3,:4]=packet
        for t in range(1,N+1):
            k=t-1
            if t==r:
                v[:,0]=v[:,3];v[:,3]=0
                v[:,0,4]+=v[:,0,0]
            elif t>r:
                moved=np.zeros_like(v)
                for i in range(3):
                    for j,weight in enumerate(A.PORT_P[i]):
                        if weight==0:continue
                        part=v[:,i]*weight
                        part[:,:4]*=A.phasors(A.PORT_THETA[j])
                        if i!=0 and j==0:part[:,4]+=part[:,0]
                        moved[:,j]+=part
                v=moved
            nxt=np.zeros_like(v);nxt[4]=v[4]
            fired=np.zeros_like(v[0])
            for x in range(4):
                f,b,stay=A.reactor(x)
                ledger[k,2]+=f*v[x,:,0].real.sum()
                ledger[k,3]+=b*v[x,:,0].real.sum()
                nxt[x]+=stay*v[x]
                if x:nxt[x-1]+=b*v[x]
                if x<3:nxt[x+1]+=f*v[x]
                else:fired+=f*v[x]
            h=A.EFF*fired[0,0].real;by=A.EFF*fired[2,0].real;fires=fired[:,0].real.sum()
            out[k,:3]+=[h,by,fires-h-by]
            phase[k]+=A.EFF*fired[0,1:4]
            lost[k,0]+=fired[:3,0].real.sum()-h
            lost[k,1]+=fired[:,4].real.sum()-h
            ledger[k,1]+=fires
            ledger[k,4]+=4*fires
            ledger[k,5]+=A.LATCH*fires
            ledger[k,6]+=A.READ*fires
            ledger[k,7]+=A.CAPTURE_COST[0]*h+A.CAPTURE_COST[1]*by
            # The independent network is driven by a second, independently prepared
            # courier. Its conditional first-contact hazard below marginalizes it exactly.
            arm=(prob[t]/prob[t:].sum() if prob[t]>0 else 0.) if det=='independent' else float(t==r)
            ledger[k,0]+=arm*nxt[4,:,0].real.sum()
            nxt[0]+=arm*nxt[4];nxt[4]*=1-arm
            v=nxt
            if t==N:
                out[k,3]+=v[:,:,0].real.sum()
                lost[k,0]+=v[:,:3,0].real.sum()
                lost[k,1]+=v[:,:,4].real.sum()
                ledger[k,4]+=np.arange(4)@v[:4,:,0].real.sum(axis=1)
                ledger[k,5]+=A.LATCH*v[:4,:,0].real.sum()
    return [format_row(route,det,t+1,out[t],phase[t],*lost[t],ledger[t]) for t in range(N)]

def main():
    exp=Path('id.txt').read_text().strip()
    design,fixture=load('plan.json'),load('held.json')
    rows=[]
    for route,n in design['blind_launch_commands'].items():
        if exp=='G187':
            bond=A.bond_specimen(n,fixture[route]['triple_brace'])
            for depth,readers,goal in A.rod_scan(bond,0,3*n):
                rows.append(dict(route=route,layer=depth,new_contacts=readers,goal_click=goal))
        else:
            for case in cases(exp):
                lam={'as_built':fixture[route]['retention'],'first':0.,'second':.8,'erased':0.}[case]
                for det in ('encounter','independent'):
                    rows.extend([dict(**r,case=case) for r in observe(route,n,det,lam)])
    write_csv('measurements.csv.gz',rows)
    if exp=='T123':
        write_csv('held-words.csv',[dict(route=route,word=''.join(map(str,modes)),probability=prob)
            for route,n in design['blind_launch_commands'].items()
            for modes,prob in A.word_probabilities(n,fixture[route]['retention'])])
if __name__=='__main__':main()
