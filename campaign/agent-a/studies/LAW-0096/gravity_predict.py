import numpy as np,json
from apparatus import axes,rows,prepare
def forecast(row,K):
    x,k=axes(320)
    M=row[1]
    q=K.sum(1)@(1-np.cos(k))/M
    g=prepare(row,320)
    E=sum(a*(1-np.vdot(g,np.roll(g,1,d)).real) for d,a in enumerate([1+1/M,1/1.15+1/M]))
    A,B=24,64
    u=3+E
    m=u-u*u/(2*A)
    F=lambda mass,r: np.sqrt(1-2*mass/r)
    total=m+3*F(m,B)-9/(2*B)
    def calc(h):
        return np.array([F(h,A)*F(total,B)/F(h,B),h/(1600*F(h,40)),
                2*F(h,B)*(A/F(h,A)+B-A+2*h*np.log((B-2*h)/(A-2*h))), F(total,128)])
    h=m-q*(1-u/A+q/(2*A))
    return dict(E=E,q=q,adm=total,dm=m-h,delta=(calc(h)-calc(m)).tolist())
json.dump({r[0]:forecast(r,np.load('sp_%d_320_360.npz'%i)['power']) for i,r in enumerate(rows)},open('gr_lock.json','w'),indent=2)
