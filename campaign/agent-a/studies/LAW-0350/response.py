"""Finite switching. Spectra omit a fixed positive constant per channel."""
import numpy as np
from math import pi,exp,expm1,sqrt,factorial,comb
from scipy.integrate import quad
from bounds import branches
import csv
Hs=[2*sqrt((float(a)+float(b))/2) for a,b in branches]
def spectrum(w,H,n,bath=False):
    x=2*pi*w/H
    v=H if x==0 else 2*pi*w/expm1(x) if x<690 else 0.
    for j in range(1,n):v*=(w*w+j*j*H*H)
    if bath and n==3:v*=1-(10/3)*H*H/(w*w+4*H*H)
    return v
def read(E,H,n,s,bath=False):
    return quad(lambda t:exp(-t*t)*spectrum(E+t/s,H,n,bath)/sqrt(pi),-12,12,
                epsabs=1e-16,epsrel=2e-12,points=[0],limit=300)[0]
def moment(k,s,compact):
    if compact:
        # chi=cos^4(pi*t/2s) on [-s,s]. Fourier harmonics 6,4,1 in units of 1/16.
        return (36*0**k+32*(pi/s)**k+2*(2*pi/s)**k)/70
    return factorial(k)/factorial(k//2)/(4*s*s)**(k//2)
def odd(E,H,n,s,compact):
    poly=np.poly1d([1.,0.])
    for j in range(1,n):poly=poly*np.poly1d([1.,0.,(j*H)**2])
    return sum(poly[i]*sum(comb(i,k)*E**(i-k)*moment(k,s,compact) for k in range(0,i+1,2))
               for i in range(1,2*n,2))/E
def main():
    ratios=[]
    print('branch width E=.2 ratios W O Jt T00 thermalBathJx/JtExc')
    for branch,H in enumerate(Hs):
        for s in [1,5,20,80]:
            r=[read(.2,H,n,s)/read(-.2,H,n,s) for n in range(1,5)]
            c=read(.2,H,3,s,True)/read(.2,H,3,s)
            assert 0<c<1
            print(branch,s,*['%.9f'%x for x in [*r,c]])
            if s==20:ratios.append(r[0])
        print('asymptote %.10f'%exp(-.4*pi/H))
    assert ratios[1]/ratios[0]>10
    with open('response.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('branch width compact n E plus minus oddOverE'.split())
        for branch,H in enumerate(Hs):
            for s in [5,20]:
                for compact in [False,True]:
                    b=[];errors=[];noise=[]
                    for n,g in zip([2,3,4],[7.,.25,11.]):
                        gaps=np.array([.1,.2,.4,.8][:n])
                        data=[]
                        for E in [*gaps,1.]:
                            exact=g*odd(E,H,n,s,compact)
                            if not compact:
                                a=g*read(E,H,n,s)/(2*pi);d=g*read(-E,H,n,s)/(2*pi)
                                val=(d-a)/E
                                assert abs(val/exact-1)<1e-6
                            else:a=d=None;val=exact
                            w.writerow([branch,s,int(compact),n,E,*['%.11g'%t if t!=None else '' for t in [a,d,val]]])
                            data.append(val)
                        B=np.linalg.inv(np.vander(gaps**2,increasing=True))
                        t=B@data[:-1]
                        beta=t[-2]/t[-1];b.append(beta)
                        assert abs(t[-1]/g-1)<1e-6
                        errors.append(abs((sum(t)-data[-1])/g))
                        # Local worst-case error on beta per fractional perturbation of each odd difference
                        noise.append(sum(abs((B[-2]-beta*B[-1])*data[:-1]/t[-1])))
                    u=(3*b[1]-10*b[0])/5;v=(5*b[0]-b[1])/5
                    err=max(abs(u-H*H),abs(v-moment(2,s,compact)),abs(5*b[2]-21*b[1]+35*b[0]),*errors)
                    assert err<1e-6
                    print('fit',branch,s,int(compact),'b2 b3 b4 H2 v',*['%.8f'%t for t in [*b,u,v]],'pass',bool(err<1e-6),'localRelH2Slope %.4f'%((3*noise[1]+10*noise[0])/(5*u)))
if __name__=='__main__':main()
