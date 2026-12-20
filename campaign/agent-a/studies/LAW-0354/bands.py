"""Finite energy spectroscopy. Endpoints at multiples of the highest threshold."""
from flint import acb_mat,arb,ctx
import numpy as np
from scipy.integrate import quad
from math import log1p,pi
import csv
ctx.prec=384
P=arb.pi()**2
def masses(r,w,anti,uniform):
    n=len(r)
    if uniform:
        return [arb(0) if j==0 and not anti else 4*(arb.pi()*(2*j+int(anti))/(2*n)).sin()**2 for j in range(n)]
    B=acb_mat(n,n)
    for i in range(n):
        j=(i+1)%n
        B[i,i]=(1/r[i]+1/r[i-1])/w[i]
        B[i,j]=B[j,i]=(1 if anti and not j else -1)/r[i]/(w[i]*w[j]).sqrt()
    e=B.eig()
    assert all(z.imag.contains(0) for z in e)
    # The one periodic zero is known from the first difference operator.
    assert sum(z.real.contains(0) for z in e)==int(not anti)
    return [arb(0) if z.real.contains(0) else z.real for z in e]
def finite(m,S):
    # integral of s*[f,h](4m^2/s); m denotes mass squared.
    if m.is_zero():return S*S/2,S*S/2
    t=4*m
    v=(S/t).sqrt().acosh()
    i0=(4*v).sinh()/16-v/4
    i1=(2*v).sinh()/2-v
    i2=2*(v-v.tanh())
    return t*t*(i0-7*i1+21*i2),t*t*(i0+3*i1-4*i2)
def transfer(r,w):
    order=list(zip(map(float,r),map(float,w)))
    def y(s):
        a,b,c,d=1.,0.,0.,1.
        u=0.
        for R,W in order:
            c+=s*W*a
            d+=s*W*b
            u+=s*W*b+R*c
            a+=R*c
            b+=R*d
        return s*log1p(4/u)/(8*pi*pi)
    return quad(y,0,np.inf,epsabs=1e-16,epsrel=1e-11,limit=250)[0]
def run(n,j,r,w):
    r=[arb(float(x)) for x in r];w=[arb(float(x)) for x in w]
    pair=[(sign,m) for sign in [1,-1] for m in masses(r,w,sign==1,j<0)]
    for k in [1,2]:
        assert sum(e*m**k for e,m in pair).contains(0)
    z=sum(e*m*m*m.log() for e,m in pair if not m.is_zero())/(16*P)
    assert z>0
    ref=transfer(r,w)
    assert abs(ref/float(z)-1)<1e-6
    # Round endpoint outward to integer 1e-6 hopping-squared units.
    U=arb(int(4e6*max(float(m) for e,m in pair))+1)/1000000
    assert all(U>4*m for e,m in pair)
    ratio=arb(3)/13*(2*n+arb(1)/(2*n-1))
    ret=[];prev=None
    for fac in (2,8,32):
        S=fac*U
        ab=[(e,*finite(m,S)) for e,m in pair]
        F=-sum(e*x for e,x,y in ab)/(6240*P)
        H=sum(e*y for e,x,y in ab)/(1440*P)
        edge=H+(H-F)/(ratio-1)
        lo,hi=(H,edge) if n%2 else (edge,H)
        assert lo<z and z<hi and (hi-lo).rad()<arb('1e-65')
        width=(hi-lo)/z
        if prev is not None:
            edge2=H+(H-prev)/(4**(n-2)-1)
            assert min(H,edge2)<z and z<max(H,edge2)
        prev=H
        # Compare full spectral rule via analytic tail coefficients, through degree 150.
        # All k>=3 coefficients are bounded by 30 for either kernel.
        M=[(e,4*m/S) for e,m in pair]
        x0,x1=arb(-1)/2,arb(-1)/8
        tf=th=arb(0)
        for k in range(3,151):
            x2=x1*(2*k-3)/(2*k)
            mom=sum(e*m**k for e,m in M)/(k-2)
            tf+=(x2-7*x1+21*x0)*mom
            th+=(x2+3*x1-4*x0)*mom
            x0,x1=x1,x2
        bound=60*n*S*S*arb(fac)**(-151)/(149*(1-arb(1)/fac))
        assert abs(F-S*S*tf/(6240*P)-z)<bound/(6240*P)+arb('1e-65')
        assert abs(H+S*S*th/(1440*P)-z)<bound/(1440*P)+arb('1e-65')
        assert bound/(1440*P*z)<arb('1e-30')
        ret.append((float(F),float(H),float(lo),float(hi),float(width)))
    return float(z),ref,float(U),ret
if __name__=="__main__":
    with open('bands.csv','w',newline="") as out:
        c=csv.writer(out,lineterminator='\n')
        c.writerow('n trial factor U rho_log rho_transfer F H low high relative_width'.split())
        print("n trials uniformRho uniform_n4Rho factor medianWidth maxWidth below1percent")
        for n in (3,4,5,8,12):
            rng=np.random.default_rng(35400+n)
            widths=[]
            for j in range(-1,16):
                if j==-1:r=w=np.ones(n)
                else:
                    k,w=np.exp(rng.uniform(-1,1,(2,n)))
                    r=1/k;r/=r.mean();w/=w.mean()
                z,ref,U,rows=run(n,j,r,w)
                if j==-1:
                    rho=z
                    old={3:1.2339702739,4:.8674497693,8:.6615211960}
                    if n in old:assert abs(rho*n**4-old[n])<1e-8
                widths.append([row[-1] for row in rows])
                for fac,row in zip([2,8,32],rows):
                    c.writerow([n,j,fac]+['%.12g'%a for a in [U,z,ref,*row]])
            for fac,x in zip([2,8,32],np.array(widths).T):
                print(n,len(x),'%.9g %.9g'%(rho,rho*n**4),fac,'%.5g %.5g'%(np.median(x),x.max()),int(sum(x<.01)))
