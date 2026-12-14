"""Finite junction, brake, moving receipt, local reset and adversarial controls."""
import numpy as np
from scipy.linalg import eigh,expm
from math import comb
import csv
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def check(x,y=0,tol=1e-9):
    err=np.max(abs(np.asarray(x)-y))
    assert err<tol,(x,y,err)
    return err
def graph(r=4,d=3,g=.5,shift=0,kind='real'):
    p=5*r+2+d;n=p+1;M=4*n;m=d+r
    # indices R0=p, S0=p+1, R1=p+2, S1=p+3, ...
    R=p+2*np.arange(M+1);S=R+1
    H=np.zeros((len(range(p+2*M+2)),)*2,dtype=float)
    def link(i,j,w=1):
        H[i,j]=-w;H[j,i]=-w
    link(np.arange(p),np.arange(1,p+1))
    link(R,S,g)
    link(R[1:-1],R[2:]);link(S[:-1],S[1:])
    if kind=='flux':link(R[m-1],R[m],-1)
    if kind=='counter':link(R[0],R[1]);link(S[0],S[1],0)
    if kind=='single':H[S[0],S[0]]=shift
    else:H[S,S]=shift
    return H,R,S,m
def pinched(e,v,eps):
    # Combine degenerate amplitudes before forming probabilities.
    groups=np.r_[0,1+np.flatnonzero(np.diff(e)>eps)]
    return np.sum(abs(np.add.reduceat(v*v[0],groups,axis=1))**2,axis=1)
def run():
    default=[(2,0),(4,0),(4,3),(4,9),(6,3),(12,3),(24,9)]
    cases=[(r,d,.5,0,'real') for r,d in default]
    cases+=[(4,3,g,0,'real') for g in (0,1/32,.25,1,2,8)]
    cases+=[(4,3,.5,delta,'real') for delta in (.5,-.5,10)]
    cases+=[(4,3,0,0,'counter'),(4,3,.5,0,'flux')]
    cases+=[(4,3,.5,delta,'single') for delta in (1,5,10,30,100)]
    data=[];grid=[];diagnostics=[]
    for r,d,g,shift,kind in cases:
        H,R,S,m=graph(r,d,g,shift,kind)
        n=R[0]+1;M=len(R)-1
        e,V=eigh(H,driver='evd');p=pinched(e,V,1e-11)
        # Explicitly preserve exact blocked components for disconnected controls.
        if g==0 and kind!='counter':check(p[S].sum())
        err=max(check(sum(p),1),check(p,pinched(e,V,1e-9),1e-7),
                check((e**2)@(V[0]**2),1))
        keep=p[S[m:]].sum();blank=p[R[m:]].sum()+keep
        if (g,shift,kind)==(.5,0,'real'):assert keep>5/98
        if shift==10 and kind=='real':assert keep<=(3.5/10)**2
        gap=min(np.diff(e))
        data.append(dict(r=r,d=d,g=g,shift=shift,kind=kind,size=len(H),minGap=gap,
            prefix=p[:R[0]].sum(),rotor=p[R].sum(),latch=p[S].sum(),receipt=blank,
            blankLatch=keep,blankRotor=blank-keep,err=err))
        if (r,d)!=(4,3) or kind=='single':continue
        for t in (0,8,24,48,96,192,384):
            psi=V@(V[0]*np.exp(-1j*t*e))
            P=abs(psi)**2
            spin=P[R].sum();brake=P[S].sum()
            # Full derivative i[H,P_S] in units of J/hbar.
            torque=2*g*(psi[R].conj()@psi[S]).imag
            derivative=2*(psi[S].conj()@(-1j*H@psi)[S]).real
            echo=V@(np.exp(-1j*t*e)*(V.T@psi.conj()))
            err=max(check(sum(P),1),check(psi.conj()@H@psi),check(derivative,torque),
                    check(echo,np.eye(len(e))[0]))
            if (g,shift,kind)==(.5,0,'real'):
                U=expm(-1j*t*H)
                err=max(err,check(U[:,0],psi),check(U[0],psi))
                diagnostics.append(dict(t=t,torque=torque,hiddenCoherence=0,
                     rotor=spin,latch=brake,localCoherence=2*(psi[R[m:]].conj()@psi[S[m:]]).imag))
            grid.append(dict(g=g,shift=shift,kind=kind,t=t,prefix=sum(P[:R[0]]),
                rotor=spin,latch=brake,joint=sum(P[S[m:]]),blankRotor=sum(P[R[m:]]),
                torque=torque,err=err))
    save('occupation',data);save('motion',grid);save('coherence',diagnostics)
    print('rows',len(data),'grid',len(grid),'largest residual',max(x['err'] for x in grid+data))
    print('nominal',data[2])
if __name__=='__main__':run()
