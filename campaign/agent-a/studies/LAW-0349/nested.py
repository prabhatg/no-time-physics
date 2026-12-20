"""Exploratory finite-count test of the two-root curvature inversion."""
import numpy as np
from curvature import truth,roots,H0
import csv
def G(x,k):
    u=k*x
    safe=np.maximum(u,1e-4)
    return np.where(u<1e-4,x*x*(1+u*(2/3+u*(.5+.4*u))),
        2*x*x*(-np.log1p(-safe)-safe)/safe**2)
def inv(v,k):
    x=np.sqrt(v)
    for _ in range(7):
        x=x-(G(x,k)-v)*(1-k*x)/(2*x)
    assert np.max(abs(G(x,k)/v-1))<1e-8
    return x
def res(H,V):
    k=H[:,None]**2/4
    x,y=inv(V[:,:,0],k),inv(V[:,:,1],k)
    a=np.zeros_like(x);b=np.minimum(x,y)
    for _ in range(41):
        l=(a+b)/2
        m=G(l,k)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-k*l))
        s=m<V[:,:,2]
        a=np.where(s,l,a);b=np.where(s,b,l)
    q=(x-l)*(y-l)/(l*(1-k*x)*(1-k*y))
    return q[:,0]-q[:,1]
def main():
    B=np.array([[1,0,1],[0,1,1],[0,0,1]])
    M=np.block([[B,0*B],[B,B]])
    means=np.array([truth(o,H0)[[0,1,3]] for o in roots])
    rates=np.linalg.solve(M,means.ravel())
    assert abs(res(np.array([H0]),means[None])[0])<1e-9
    n=2048
    with open('nested.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('dose trial X Y XY oldX oldY oldXY bracket H'.split())
        for dose in (24576,10**6,10**9):
            counts=np.random.default_rng(349007+dose).poisson(rates*dose,size=(n,6))@M.T
            V=counts.reshape(n,2,3)/dose
            assert (np.linalg.solve(M,counts.T)>0).all()
            lo=np.zeros(n);hi=np.full(n,1.4)
            left=res(lo,V);right=res(hi,V)
            good=(left>=0)&(right<=0)
            for _ in range(29):
                h=(lo+hi)/2
                positive=res(h,V)>0
                lo=np.where(positive,h,lo);hi=np.where(positive,hi,h)
            for i,row in enumerate(counts):
                w.writerow([dose,i,*row,int(good[i]),'%.7f'%h[i] if good[i] else ''])
            r=h[good]/H0
            print(dose,'missing',n-len(r),'wrong low high',sum(left<0),sum(right>0),'q10 median q90 relativeRMS pass15all',
                  *('%.6f'%x for x in [*np.quantile(r,[.1,.5,.9]),np.sqrt(np.mean((r-1)**2)),sum(abs(r-1)<=.15)/n]))
if __name__=='__main__':main()
