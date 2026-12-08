from util import *
from direct import block,prepare
from scipy.linalg import expm
from fractions import Fraction as F
import sys
out=Path(sys.argv[1]);J=hopping();U=attractions();rows=[];events=[];tests=[];data={}
st=read('G92_standards.csv');half=F(int(st[0]['returned'])-int(st[0]['emitted']),2)
# Spectroscopic and source measurements below use independently assembled matrices.
for lab,a,h,j in [('reference',F(1),1.,1.),('optical',F(3,2),1.,1.),('uniform',F(3,2),2/3,2/3),('selective',F(3,2),1.,2/3)]:
    ha=block(32,J*j,U['A']*h);hb=block(32,J*j,U['B']*h)+.4*h*np.eye(32)
    src=-J*j*(np.eye(9,k=1)+np.eye(9,k=-1))
    for tiles in [1,2]:
        ua=prepare(32,J*j,U['A']*h)[1]/np.sqrt(2);ub=prepare(32,J*j,U['B']*h)[1]/np.sqrt(2)
        live=np.eye(9)[:,0].astype(complex);time=F(0);lost=0.
        for i in range(1,9):
            t0=time
            for leg,sites in [('out',range(1,tiles+1)),('return',range(tiles-1,-1,-1))]:
                for site in sites:
                    time+=half*a
                    events.append(dict(support=lab,mirror=tiles,visit=i,leg=leg,site=site,stamp_A=str(time)))
            tau=float((time-t0)/(2*half))
            ua=expm(-1j*tau*ha)@ua;ub=expm(-1j*tau*hb)@ub
            live=expm(-1j*tau*src)@live;click=np.linalg.norm(live[1:])**2;live[1:]=0;lost+=click
            surv=abs(live[0])**2
            if i in [1,2,4,8]:
                px=np.linalg.norm((ua+ub)/np.sqrt(2))**2;py=np.linalg.norm((ua-1j*ub)/np.sqrt(2))**2
                row=dict(case=f'{lab}:{tiles}:{i}',stamp_A=int(time),p_x=px,p_y=py,no_click=surv,first_at_n=click)
                rows.append(row);data[lab,tiles,i]=row
            tests.append((f'{lab}:{tiles}:{i} detector closure',abs(lost+surv-1),'<=',1e-12))
for tiles in [1,2]:
 for n in [1,2,4,8]:
    a=data['reference',tiles,n];b=data['uniform',tiles,n];c=data['selective',tiles,n]
    tests.extend([(f'{tiles}:{n} uniform matter transfer',max(abs(a[k]-b[k]) for k in ['p_x','p_y','no_click','first_at_n']),'<=',1e-9),
                  (f'{tiles}:{n} matched radar and source',max(abs(b[k]-c[k]) for k in ['stamp_A','no_click','first_at_n']),'<=',1e-12),
                  (f'{tiles}:{n} boundary stretch',abs(b['stamp_A']/a['stamp_A']-1.5),'<=',0)])
tests.append(('matched decay and radar miss bound Ramsey',max(abs(data['uniform',t,n][k]-data['selective',t,n][k]) for t in [1,2] for n in [1,2,4,8] for k in ['p_x','p_y']),'>=',.1))
save(out,'echo_events.csv',events);compare(out,rows,tests)
