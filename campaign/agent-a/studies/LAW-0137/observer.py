"""Forecast uses model constants, harmonic label and gate size. No time stamps."""
from itertools import product
from collections import Counter
import csv, math
import numpy as np
N=2**20
delta=1/10000
def forecast(n,model,on):
    # local ROM in units of squared ratios, no sampled modes
    return 2-(on and model=='A')*delta*(1-1/n**2)
def rates(n,model,on,sign,fault='clean'):
    Q=n*n
    # alternate implementation by a Hermitian stiffness eigenproblem
    m=sign*.01*on
    p=Q*1.
    if model=='A':p+=(1-Q)*m*m
    if fault=='dispersion':p+=on*(Q-1)*(Q-4)/100000
    K=np.array([[p,1j*n*m],[-1j*n*m,Q]])
    eig=np.linalg.eigvalsh(K)
    assert min(eig)>0 and max(eig)<4*Q
    return np.sqrt(eig/Q)
def read(freq,phases,order,mode):
    # Stroboscopic edge count. Equivalent to a merged monotone event stream.
    regs=[0,0]
    for i in order:
        end=N*freq[i]+phases[i]
        if mode=='edge':
            regs[i]=math.floor(end)
            assert abs(regs[i]-N*freq[i])<=1
        else:
            regs[i]=(round(end*128)-round(phases[i]*128))/128
            assert abs(regs[i]-N*freq[i])<=.02
    return regs
rows=[]
for n,model,on,sign,phase,order,mode,fault in product(
        (1,2,3),'AB',(0,1),(-1,1),((.13,.87),(.96,.41)),
        ((0,1),(1,0)),('edge','phase'),('clean','silent','pileup','unarmed','blind_loss','dispersion')):
    pred=forecast(n,model,on)
    budget=8e-6 if mode=='edge' else 1.6e-7
    # A hidden response or missed edges occur only after arming.
    R=rates(n,model,on,sign,fault)
    A,B=read(R,phase,order,mode)
    if fault=='blind_loss':B-=512
    val=''
    if fault=='silent':status='missing';B=''
    elif fault=='pileup':status='unresolved';A,B=A+B,''
    elif fault=='unarmed':status='revoked';A=B=''
    else:
        val=(A*A+B*B)/N**2
        status='success' if abs(val-pred)<=budget else 'error'
    if fault=='clean': assert status=='success'
    if fault=='dispersion':assert (status=='error')==(on==1 and n==3)
    if fault=='blind_loss':assert status=='error'
    rows.append([n,model,on,sign,phase[0],phase[1],order[0],mode,fault,
                 '%.12f'%pred,budget,A,B,'' if val=='' else '%.12f'%val,status])
with open('records.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['n','theory','bias','direction','phi0','phi1','first','reader','challenge','armed','band','count0','count1','trace','status'])
    out.writerows(rows)
print(len(rows),Counter(x[-1] for x in rows))
for fault in sorted(set(x[8] for x in rows)):
    sel=[x for x in rows if x[8]==fault]
    print(fault,len(sel),Counter(x[-1] for x in sel))
for n in range(1,4):
    print('n',n, 'trace A B',forecast(n,'A',1),forecast(n,'B',1),
          'difference',forecast(n,'A',1)-forecast(n,'B',1))
    if n>1:assert forecast(n,'A',1)+2*8e-6 < forecast(n,'B',1)
# Exact rotation count compared with a discrete merge for arbitrary rational phases.
from fractions import Fraction as F
for r,p in product([F(9,10),F(41,40),F(1)],[F(0),F(33,100),F(1,2)]):
    for gate in (1,16,40):
        stream=[(j-p)/r for j in range(1,2*gate+1)]
        assert sum(0<t<=gate for t in stream)==math.floor(r*gate+p)
print('27 rational finite-stream controls, gate tie included')
