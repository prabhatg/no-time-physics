"""Receives only work at 0,-4 and two physical masses. No pole lists or on-shell data."""
from pathlib import Path
import numpy as np
from math import sqrt
a,b=3/5,15/17
I=np.eye(6)
def fmt(*xs):return ' '.join(format(x,'.10g') for x in xs)
def calibration():
    lines=iter(Path('cal.dat').read_text().splitlines())
    for header in lines:
        name,l,h=header.split()
        data=[]
        for s in [0,-4]:
            M=np.zeros((6,6))
            for j in range(21):
                u,i,k,t=next(lines).split();assert float(u)==s
                M[int(i),int(k)]=float(t)
            for i in range(6):
                for k in range(i+1,6):
                    M[i,k]=M[k,i]=(M[i,k]-M[i,i]-M[k,k])/2
            data.append(M)
        l,h=float(l),float(h)
        t=sqrt((4-(l+h)**2)*(4-(l-h)**2))/2/sqrt(1-l*l)
        yield name,*data,t
def bounds(B,F,eps):
    if F is None:return B*16/15,B*4/3
    A=2*F-B;X=np.linalg.solve(A,B)
    L=(B+B@X)/2
    U=(B+((a+b)*B-A)/(a*b))/2
    L-=eps*((I+X).T@(I+X)+2*X.T@X)/2
    U+=eps*((1+a)*(1+b)+2)/(2*a*b)*I
    return (L+L.T)/2,(U+U.T)/2
def project(L,U):
    P=(U+L)/2;D=(U-L)/2
    rad=np.sqrt(np.maximum(0,D[0,0]*np.diag(D)))
    return P[0]-rad,P[0]+rad
def odds(L,U,t):
    low,high=project(L,U)
    if low[1]<=0 or low[2]<=0:return (0,1),None
    P=(U+L)/2;D=(U-L)/2
    x,y=P[0,1:3];r=D[0,0]
    a=x*x-r*D[1,1];b=x*y-r*D[1,2];c=y*y-r*D[2,2]
    disc=sqrt(max(0,b*b-a*c))
    slope=np.array([(b-disc)/a,(b+disc)/a])
    return t*slope**2/(1+t*slope**2),slope
if __name__=='__main__':
    for name,B,F,t in calibration():
        for eps in [None,0,.0001,.001]:
            L,U=bounds(B,F if eps!=None else None,eps or 0)
            assert np.linalg.eigvalsh(U-L)[0]>-2e-9
            o,s=odds(L,U,t)
            print(name,'error',eps,'fraction',fmt(*o))
            if eps==0:
                for lab,col in zip(['low','high'],project(L,U)):print(lab,fmt(*col))
                if name=='single':print('collapse forecast',np.max(abs(L-U))<1e-8,'Jensen point check',np.max(abs(L-1.125*B))<1e-8)
            if eps==.0001 and name=='ref':
                print('width_under_.10',o[1]-o[0]<.10,'exclude_.76404',o[1]<.76404)
