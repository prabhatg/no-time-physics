"""Solve past null intersections and integrate proper time at the receiver."""
import numpy as np
from numpy import pi,cos,sin,sqrt
import csv

def echoes(phi,w,e,A,s,side):
    # All world lines are parameterized by coordinate phase.
    def hub(p):return -1.25*s*A*sin(p)
    def tip(p):return side+A*((side-e)*cos(p)+s*sin(p))
    bounce=phi-w
    for _ in range(9):
        bounce=phi-w*side*(tip(bounce)-hub(phi))
    launch=bounce-w
    for _ in range(9):
        launch=bounce-w*side*(tip(bounce)-hub(launch))
    assert np.all(launch<bounce) and np.all(bounce<phi)
    assert max(abs(phi-bounce-w*abs(tip(bounce)-hub(phi))))<3e-15
    assert max(abs(bounce-launch-w*abs(tip(bounce)-hub(launch))))<3e-15
    x,b=np.polynomial.legendre.leggauss(12)
    half=(phi-launch)/2
    v=-1.25*w*s*A*cos(launch[:,None]+half[:,None]*(1+x))
    # Stable excess over the resting two-way time of 2.
    return side*(2*tip(bounce)-hub(phi)-hub(launch))-2-half/w*((v*v/(1+sqrt(1-v*v)))@b)

def area(r,l):return r@(np.roll(l,-1)-np.roll(l,1))/2

def run():
    errors=[];differences=[];ratios=[];nulls=[]
    with open('echoes.csv','w') as f:
        row=csv.writer(f,lineterminator='\n').writerow
        row('omega contrast amplitude sign warped N area scaled predicted extrapolated'.split())
        for w in (.4,.6):
            for e in (0.,.2):
                for s in (1,-1,0):
                    pred=-8*pi*s*(1+1.25*cos(w))
                    for A in (.001,.0005,0.):
                        for warped in (0,1):
                            extrap=[]
                            for N in (1024,2048,4096):
                                p=np.arange(N)*2*pi/N
                                if warped:p+=.37+.27*sin(p)
                                r,l=(echoes(p,w,e,A,s,k) for k in (1,-1))
                                raw=area(r,l)
                                assert abs(raw+area(r[::-1],l[::-1]))<1e-17
                                val=raw/A**2 if A else 0.
                                if N>1024:extrap.append((4*val-prev)/3)
                                row([w,e,A,s,warped,N,raw,val,pred if A else 0.,extrap[-1] if extrap else ''])
                                prev=val
                            if A*s:
                                err=abs(extrap[-1]/pred-1)
                                errors.append(err)
                                differences.append(abs((extrap[-1]-extrap[-2])/pred))
                                if warped:differences.append(abs((extrap[-1]-uniform)/pred))
                                else:uniform=extrap[-1]
                                if A==.001:
                                    if not warped:coarse=[]
                                    coarse.append(err)
                                else:ratios.append(coarse[warped]/err)
                            else:
                                if not A:assert raw==0
                                nulls.append(abs(extrap[-1]))
    print('Max relative error, max extrapolation or sampling shift, min improvement, max null')
    print(max(errors),max(differences),min(ratios),max(nulls))
    assert max(errors)<.001 and max(differences)<1e-7 and min(ratios)>3 and max(nulls)<1e-8
if __name__=='__main__':run()
