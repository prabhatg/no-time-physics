"""Synthetic source only. No optimization or continuation here."""
import numpy as np
from math import pi,sqrt,exp
from scipy.linalg import eigh
from pathlib import Path

def fmt(*xs): return ' '.join(format(x,'.12g') if abs(x)>1e-11 else '0' for x in xs)
def source():
    v=exp(-1)*(781/840-pi/30)/45
    g=exp(-1)*29/945
    cal=[];hold=[];cols=[]
    for name,k in [('ref',.25),('mirror',2/(1+v)-.25),('single',.25)]:
        m=np.array([4,5,6,7,8,5,8,7,6,5,4,7]) if name!='single' else np.full(12,6)
        L=np.array([[1+v,-1.],[-1.,1.]])
        K=np.array([[1.,-k],[-k,1+k*k]])
        z,U=eigh(L,K)
        u,w=U[0]**2
        T=np.eye(6);T[1:,0]=[u,sqrt(u*w),w,1,1]
        h=np.arange(1,7)*(-1.)**np.arange(6)
        O=np.eye(6)-2*np.outer(h,h)/(h@h)
        V=T@np.hstack((np.eye(6),O))/sqrt(2)
        def C(s):return (V*(m*m/(m*m-s)))@V.T
        # simulate clamped work probes. Each readout is twice the exchange action.
        cal.append(name+' '+fmt(*np.sqrt(z)))
        for s in [0,-4]:
            for i in range(6):
                for j in range(i,6):
                    p=np.eye(6)[i].copy()
                    if i!=j:p[j]+=1
                    cal.append(f'{s} {i} {j} '+fmt(p@C(s)@p))
        # Independent 13 dimensional neutral mass diagonalization and vertex
        N=np.diag(np.r_[4+.01*C(4)[0,0],m*m])
        N[0,1:]=N[1:,0]=-.1*m*V[0]
        E,Q=eigh(N)
        q=Q[:,0]*np.sign(Q[0,0])
        vertex=(q[1:]*m)@V[1:4,:].T*(g/.1)
        assert abs(E[0]-4)<1e-11 and min(E[1:])>15.999999
        assert np.max(abs(vertex-q[0]*g*C(4)[0,1:4]))<1e-11
        p=sqrt(1-z[0]);r=sqrt((4-sum(z))**2-4*np.prod(z))/4
        wt=p*vertex[0]**2+2*r*vertex[1]**2
        st=.75*(g/.1)**2*np.linalg.eigvalsh(C(0)[1:4,1:4]+.01*np.outer(C(0)[1:4,0],C(0)[1:4,0])/(N[0,0]-.01))[-1]
        print(name,'M0sq,Z,fullMaxMass,sufficientQuartic,LL,LH,HH,width,mixed')
        print(fmt(N[0,0],q[0]**2,np.sqrt(E[-1]),st,*vertex,wt/(32*pi),2*r*vertex[1]**2/wt))
        assert st<.25
        hold.append(name+' '+fmt(2*r*vertex[1]**2/wt))
        hold.extend(fmt(*a) for a in C(4))
    Path('cal.dat').write_text('\n'.join(cal)+'\n')
    Path('held.dat').write_text('\n'.join(hold)+'\n')
if __name__=='__main__':source()
