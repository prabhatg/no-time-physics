from pole import *
from scipy.optimize import brentq
from scipy.interpolate import BarycentricInterpolator
import csv
import os
root=os.path.dirname(__file__)
data=list(csv.DictReader(open(root+'/dispersion.csv')))
zeta={float(a[1]):float(a[-1]) for a in (s.split() for s in open(root+'/acoustic.log')) if a and a[0]=='56'}
jet={(float(a[1]),int(a[3])):float(a[-1]) for a in (s.split() for s in open(root+'/jet.log')) if a and a[0]=='m'}
@lru_cache(None)
def jet_inputs(m):
    h=.003
    S=mask(44,m,0,[1])[0]
    def f(k):return (mask(44,m,k,[np.cosh(k/2)])[0]-S)[1:,0]/k**2
    D=(4*f(h)-f(2*h))/3
    raw=next(float(a[5]) for a in (s.split() for s in open(root+'/jet.log')) if a and a[0]=='m' and float(a[1])==m)
    return S[1:,1:],D,raw
def jet_shift(m,b):
    S,D,Y=jet_inputs(m)
    M=S+16*b*np.diag([i.bit_count() for i in range(1,8)])
    return (Y-b/24-D@np.linalg.solve(M,D))/(b+zeta[m])
def weights(m):
    return [(0,0,0.),(0,0,2.)]+[(f,n,f/(4*pi*n)-zeta[m]) for f in (16,32) for n in (1,2,4,8)]
def scan(n,check=False):
    out=[]
    for row in data:
        if float(row['tilt'])!=0 or int(row['ray'])!=1:continue
        m=float(row['m']); p=float(row['P'])
        # Keep all continuation energies explicitly subthreshold
        assert float(row['lower_threshold'])>1.06*p
        low,hi=.991,1.003
        c0=np.linspace(low,hi,5)
        raw=mask(n,m,p,np.cosh(p*np.r_[c0,0,1.06]/2))
        interp=BarycentricInterpolator(c0,raw[:5],wi=np.array([1,-4,6,-4,1.]))
        checks=[]
        for f,j,b in weights(m):
            M=lambda c:interp(c)+gauge(p,c*p,b)
            assert b>=0
            c=brentq(lambda y:schur(M(y)),low,hi)
            up=brentq(lambda y:M(y)[0,0],low,hi)
            step=5e-5
            invres=-(schur(M(c+step))-schur(M(c-step)))/(4*step*c*p*p)
            w=raw[-2]+gauge(p,0,b)
            end=raw[-1]+gauge(p,1.06*p,b)
            gap=np.linalg.eigvalsh(end[1:,1:])[0]
            assert invres>0 and gap>0 and np.linalg.eigvalsh(w)[0]>0 and schur(end)<0
            shift=jet_shift(m,b)
            if (m,b) in jet: assert abs(shift-jet[m,b])<1e-6
            qt=np.sqrt(1+p*p*shift)
            velocities=[float(row['vPair']),float(row['vCharge']),c]
            spread=max(velocities)/min(velocities)-1
            checks.append(c)
            out.append([m,p,float(row['P_over_E0']),f,j,b,c,up,qt,float(row['vLight']),*velocities[:2],spread,1/invres,gap])
        if check:
            # Direct bracketing of each root. No Taylor substitutions.
            delta=1e-6
            pts=np.ravel(np.array(checks)[:,None]+np.array([-delta,delta]))
            # Also test monotonicity on a sparse mesh and the positive tilt control
            mesh=np.array([0,.25,.5,.75,1.,1.03,1.04,1.05,1.06])
            tests=np.r_[pts,mesh]
            raw2=mask(n,m,p,np.cosh(p*tests/2))
            for i,(f,j,b) in enumerate(weights(m)):
                z=[schur(raw2[a]+gauge(p,pts[a]*p,b)) for a in [2*i,2*i+1]]
                assert z[0]>0>z[1],z
                last=None
                for c,Q in zip(mesh,raw2[len(pts):]):
                    h=np.cosh(c*p/2)
                    R=A@np.diag([1/h if a&2 else 1. for a in range(8)])@A/8
                    D=R@(Q+gauge(p,c*p,b))@R
                    if last is not None:assert np.linalg.eigvalsh(last-D).min()>-1e-10
                    last=D
                tilt=0
                if j:
                    mat=raw2[-4:]
                    assert schur(mat[0]+gauge(p,1.03*p,b,1.1))>0 and schur(mat[-1]+gauge(p,1.06*p,b,1.1))<0
                    T=BarycentricInterpolator(mesh[-4:],mat,wi=np.array([-1,3,-3,1.]))
                    tilt=brentq(lambda y:schur(T(y)+gauge(p,y*p,b,1.1)),1.03,1.06)
                out[-len(checks)+i].append(tilt)
            print('m',m,'p/E₀',row['P_over_E0'],'Wilson-free %.9f β2 %.9f'%(checks[0],checks[1]),'matched %.9f..%.9f'%(min(checks[2:]),max(checks[2:])),flush=True)
    return np.array(out)
if __name__=='__main__':
    prev=None
    for n in (28,40,54):
        z=scan(n,n==54)
        if prev is not None:
            print(n,'refine speed %.4g residue %.4g gap %.4g'%tuple(np.max(abs(z[:,i]-prev[:,i])) for i in (6,13,14)),flush=True)
        prev=z
    np.savetxt(sys.argv[2],z,delimiter=',',fmt='%.11g',comments='',header='m,p,pOverE0,invAlpha,N,beta0,speed,noMix,quartic,Wilson,pair,charge,spread,Nresidue,endGap,tilted')
    for filt,label in ((z[:,5]==0,'induced'),(z[:,5]==2,'Wilson2'),(z[:,4]>0,'matched')):
        h=z[filt]
        print(label,len(h),'passes',sum(h[:,12]<.01),'optical max %.7g quartic max %.7g spread max %.7g minGap %.7g minNres %.7g maxNres %.7g'%(np.max(abs(h[:,6]-h[:,7])),np.max(abs(h[:,6]-h[:,8])),h[:,12].max(),h[:,14].min(),h[:,13].min(),h[:,13].max()))

    print('tilt envelope %.7f to %.7f'%(h[:,15].min(),h[:,15].max()))
    assert np.max(np.abs(z[:,6]-z[:,8]))<0.0001
