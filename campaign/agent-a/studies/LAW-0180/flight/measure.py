import numpy as np,sys
from math import pi
from pathlib import Path
out=Path(sys.argv[1])
m=.1
k0=pi/4
tgrid=np.arange(301)/20.
jgrid=np.arange(-200,201)*.001
def stream(w,L):
    # Momentum labels, lower-level corner at transverse momentum zero.
    l=np.arange(-L//(2 if w else 4),L//(2 if w else 4))
    k=l*2*pi/L
    size=len(k)
    sn=np.sin(k)
    mass=m+w*(1-np.cos(k))
    en=np.hypot(sn,mass)
    spinor=np.stack([np.sqrt((1+sn/en)/2),np.sqrt((1-sn/en)/2)],axis=-1)
    # Scalar Fourier offset. For a staggered particle the folded components
    # exchange on crossing the end of the half-zone.
    shift=np.roll(np.eye(2*size),2,axis=0)
    if not w:shift[:2]=shift[:2][::-1]
    cosx=(shift.T+shift)/2
    g=np.exp(-.25*((l-L/8)/1.25)**2)
    g=g/np.linalg.norm(g)
    psi=(g[:,None]*spinor).ravel()
    s0=np.sin(k0);c0=np.cos(k0); M0=m+w*(1-c0)
    period=L*np.hypot(s0,M0)/(s0*(c0+w*M0))
    for name,lapse,offset,shiftmass,ac in [('flat',1,0,0,0),('electric',1,.04,0,0),('lapse',.9,.04,0,0),
                                             ('mass-fixed',.9,.04,.1*m,0),('varying',1,0,0,.04)]:
        H=lapse*(np.kron(np.diag(sn),np.diag([1.,-1]))+np.kron(np.diag(mass),[[0.,1.],[1.,0.]]))
        H+=shiftmass*np.kron(np.eye(size),[[0.,1.],[1.,0.]])+np.eye(size*2)*offset+ac*cosx
        e,bases=np.linalg.eigh(H)
        assert np.sum(e>0)==size
        p=abs(bases[:,e>0].T@psi)**2
        accept=p.sum()
        p/=accept
        for n in [1,2,3]:
            t=(n+jgrid)*period/lapse
            P=abs(np.exp(-1j*np.outer(t,e[e>0]))@p)**2
            if ac==shiftmass==0:
                direct=abs(np.exp(-1j*np.outer(t*lapse,en))@(g**2))**2
                assert np.max(abs(P-direct))<1e-9
            j=np.argmax(P)
            yield name,L,n,t[j],P[j],accept,P[j]*accept,period,np.round(P,10)
def flight(w,v,n):
    v=np.array(v)
    g,a=np.polynomial.hermite.hermgauss(n)
    k=np.stack(np.meshgrid(*([g]*3),indexing='ij'),axis=-1).reshape(-1,3)
    A=np.einsum('i,j,k->ijk',a,a,a).ravel()/pi**1.5
    k=k*.22*np.sqrt(2)+k0*v/6
    # Even displacements make phase invariant under staggered folding.
    E=np.sqrt((np.sin(k)**2).sum(axis=1)+(m+w*(1-np.cos(k)).sum(axis=1))**2)
    corr=np.exp(1j*(k@v))*A
    P=np.concatenate([abs(np.exp(-1j*np.outer(t,E))@corr)**2 for t in np.array_split(tgrid,10)])
    return P
with open(out/'returns.tsv','w') as r,open(out/'ranging.tsv','w') as f:
    print('Wilson L setting n peak_time conditional accept joint flat_period',file=r)
    print('Wilson nodes dx dy dz peak_time P_at_zero P_max inferred_length',file=f)
    for w in [1,0]:
        for L in [64,128]:
            data=list(stream(w,L))
            for name,L,n,t,P,a,p,period,ps in data:
                print(w,L,name,n,*('%.10f'%x for x in (t,P,a,p,period)),file=r)
            print('Wilson',w,'L',L,'resolved',sum(row[6]>.5 for row in data),'out of',len(data))
        times=[]
        for nodes in (12,18):
            P=[flight(w,v,nodes) for v in [(6,0,0),(4,4,2),(4,-4,2)]]
            assert np.max(abs(P[1]-P[2]))<1e-10
            times.append(tgrid[np.argmax(P,axis=1)])
            for i,v in enumerate([(6,0,0),(4,4,2),(4,-4,2)]):
                t=times[-1][i]
                print(w,nodes,*v,'%.3f %.9f %.9f %.6f'%(t,P[i][0],P[i].max(),6*t/times[-1][0]),file=f)
        valid=all([np.max(abs(times[0]-times[1]))<.15,abs(times[1][1]/times[1][0]-1)<.1,max(x[0] for x in P)<.25])
        print('Wilson',w,'flight cut',valid)
