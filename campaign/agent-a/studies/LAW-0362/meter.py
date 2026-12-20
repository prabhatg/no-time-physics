"""Independent tensor contraction and counting experiment. Each arm includes silence."""
import numpy as np
from math import pi,sqrt
from pathlib import Path
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(36204)
g=.1
def setup(E,aperture='full',temp=0,n=8):
    limit=.8 if aperture=='four' else 1
    t,w=leggauss(n)
    t=t*limit;w=w*limit/2
    centers=np.arange(4*n)*2*pi/(4*n)
    eplus=np.array([1.,1j,0])/sqrt(2)
    rows=[]
    for m,spin in [(1,0),(1.7,1)]:
        if E<=2*m:continue
        v=sqrt(1-4*(m/E)**2)
        for h,wt in zip(t,w):
            for phi in centers:
                N=np.array([sqrt(1-h*h)*np.cos(phi),sqrt(1-h*h)*np.sin(phi),h])
                k=N*(E*v/2)
                # covariances of the elementary bilinears, mass and twist before detector
                M=2*E**2*(np.eye(3)-v*v*np.outer(N,N)) if spin else np.outer(2*k,2*k)
                # contract spatial stress, independently of track weighting
                D=np.zeros((3,3,3))
                for i in range(3):
                    for j in range(3):
                        D[i,j,i]+=k[j]/2
                        D[i,j,j]+=k[i]/2
                ed=((D[0,0]-D[1,1])/2+1j*D[0,1])/sqrt(2)
                def pair(a,b):return (a.conj()@M@b)
                acceptance={'full':1,'four':.8+.15*np.cos(4*phi),'two':.8+.16*np.cos(2*phi)}[aperture]
                # pair creation thermal greater function, free state and mu_charge=0
                occ=0 if temp==0 else 1/(np.exp(E/(2*temp))+(1 if spin else -1))
                factor=(1+(-1 if spin else 1)*occ)**2
                f=.002*3*v/E**2*wt/len(centers)*acceptance*factor
                B=f*pair(eplus,ed)
                rows.append([np.hypot(k[0],k[1])/2,phi,f*pair(eplus,eplus).real,f*pair(ed,ed).real,B.real,B.imag])
    return np.array(rows).T
def measure(E,ap='full',T=0,scale=1,visibility=1,n=8):
    u,phi,j,h,a,b=setup(E,ap,T,n)
    w=u*np.cos(phi);pred=j@u**2
    assert np.max(abs((a+1j*b)-u*np.exp(1j*phi)*j))<1e-13
    assert abs(pred-sum(h))<1e-10
    central=j+(g*scale)**2*h
    odd=2*g*scale*visibility*a
    coherent=np.r_[central+odd,central-odd]/2
    score=np.r_[w,-w]
    assert abs(coherent@score-2*g*scale*visibility*(j@w**2))<1e-12
    if ap!='two': assert abs(coherent@score-g*scale*visibility*pred)<1e-10
    assert min(coherent)>-1e-15
    return [(j,u**2),(g**2*scale**2*h,np.ones_like(h)),(coherent,score)]
def stats(arm):
    p,x=arm
    return p@x,p@(x*x)-(p@x)**2
def draw(N,arm):
    p,x=arm
    assert sum(p)<1 and min(p)>-1e-16
    counts=rng.multinomial(N,np.r_[np.maximum(p,0),1-sum(p)])
    obs=(counts[:-1]@x)/N
    mu,var=stats(arm); se=sqrt(var/N)
    return [N,int(counts[-1]),obs,mu,se,(obs-mu)/se]
def fmt(a):return ' '.join('%.10g'%v for v in a)
if __name__=='__main__':
    data=['energy arm starts silent observed predicted SE z']
    worst=0
    print('E currentP M shearP harmonic scoreSE_1e8 entropy_3arms')
    for E in (2.5,3.5,5,10):
        arms=measure(E)
        sm=[stats(a) for a in arms]
        m=sm[0][0]
        assert abs(sm[1][0]-g*g*m)<1e-12
        assert abs(sm[2][0]-g*m)<1e-12
        ref=measure(E,n=16)
        assert max(abs(stats(l)[0]-stats(r)[0]) for l,r in zip(arms,ref))<1e-12
        def entropy(a):
            p=sum(a[0])
            return -p*np.log(p)-(1-p)*np.log1p(-p)
        print(fmt([E,sum(arms[0][0]),m,sm[1][0],sm[2][0],sqrt((sm[2][1]+g*g*sm[0][1])/1e8),*map(entropy,arms)]))
        for N in [10**6,10**8]:
            for label,arm in zip(['current','shear','coherent'],arms):
                row=draw(N,arm)
                data.append(str(E)+' '+label+' '+fmt(row))
                worst=max(worst,abs(row[-1]))
        s=E**2;ratio=1+s*(s-25)/10000
        aa=measure(E,scale=ratio)
        alt,var=stats(aa[2])
        z=(alt-g*m)/sqrt((var+g*g*sm[0][1])/1e8)
        print(' curvature amplitude, expected difference/SE',fmt([ratio,z]))
        if E==10:assert z>5
        if E==5:
            for ap,T,vis in [('four',0,1),('two',0,1),('full',.8,1),('full',0,0),('full',0,.7)]:
                arm=measure(E,ap,T,visibility=vis)
                y=[stats(a)[0] for a in arm]
                print(ap,T,vis,'track shear harmonic ratio',fmt(y+[y[2]/(g*y[0])]))
            print('neutral equal-mass complex scalar added shear',fmt([.002*g*g*(s/20)*(1-4/s)**2.5]))
    assert worst<5
    print('largest |z|',round(worst,7))
    Path('counts.dat').write_text(chr(10).join(data)+chr(10))
