"""Equal injected energy into different neutral velocity profiles; then isolate."""
from states import *
from scipy.integrate import solve_ivp
def run(q,mode,scale=None,h=.2,T=220.,tail=60.,gamma=.11,sgn=1.,tol=2e-8,L=28,start=None):
    r,u,z,w,E=state(q,'A',h,L)
    vol=4*pi*h
    barrier=state(q,'C',h,L)[-1]-E
    x=r.copy()
    _,vec=eigh_tridiagonal(2/h**2+1-(u/x)**2,-np.ones(len(x)-1)/h**2,select='i',select_range=(mode,mode))
    work=(30. if q==3000 else 1.2) if scale is None else scale*barrier
    kick=vec[:,0]*np.sign(vec[0,0])*sgn*sqrt(2*work/vol)
    y=np.r_[u,z,z,z,w*u,kick,0.]
    if start is not None:y=start.copy()
    n=len(x)
    def read(y):
        a,b,s,c,d,p=y[:-1].reshape(6,-1)
        return a,b,s,c,d,p,(a@d-b@c)/(a@a+b@b)
    def diagnostics(y):
        a,b,s,c,d,p,w=read(y)
        E=.5*(p@p+c@c+d@d)
        for v in [a,b,s]:E+=(v@v-v[1:]@v[:-1])/h**2
        E+=potential(np.hypot(a,b),s,x).sum()
        return np.array([vol*(a@d-b@c),vol*E,y[-1],w,.5*vol*(s@s),s[0]/h])
    def fun(t,y):
        a,b,s,c,d,p,w=read(y)
        A=(a*a+b*b)/x**2
        B=s*s/x**2
        C=c+w*b
        D=d-w*a
        dy=np.empty_like(y)
        dy[:3*n]=y[3*n:-1]
        acc=dy[3*n:-1].reshape(3,-1)
        m=y[:3*n].reshape(3,-1)
        acc[:]=-2*m
        acc[:,1:]+=m[:,:-1]
        acc[:,:-1]+=m[:,1:]
        acc/=h*h
        k=1.5-2*A+1.5*A*A-B
        acc[0]-=k*a+rate*C
        acc[1]-=k*b+rate*D
        acc[2]-=(1-A+B/3)*s+rate*p
        dy[-1]=rate*vol*(C@C+D@D+p@p)
        return dy
    rate=gamma
    records=[diagnostics(y)]
    for dur in [T,tail]:
        sol=solve_ivp(fun,(0,dur),y,rtol=tol,atol=tol*1.e-2,method='DOP853',t_eval=np.linspace(0,dur,41))
        assert sol.success
        y=sol.y[:,-1]
        records.extend(diagnostics(v) for v in sol.y.T)
        rate=0.
    a=np.array(records)
    assert max(abs(a[:,0]-q))<.003
    assert max(abs(a[:,1]+a[:,2]-a[0,1]))<.003
    return a
if __name__=='__main__':
    out('Q grid mode energy ratio W_heat w_read O_min O_max signed_s_class')
    for q in [3000,10000]:
        for h in [.2,.14]:
            for mode in [0,5]:
                a=run(q,mode,h=h,T=400,tail=120,tol=2e-9)
                tail=a[-41:]
                O=tail[:,4]
                out(q,h,mode,round(a[0,1],3),round(a[0,0]/q,5),round(a[-1,2],3),
                    round(tail[:,3].mean(),5),round(O.min(),0),round(O.max(),0),int(tail[-1,-1]>1))
                assert (O.min()>500 if mode==0 else O.max()<1)
                assert abs(tail[:,3].mean()-state(q,'B' if mode==0 else 'A',h,28)[3])<.003
        neg=run(q,0,h=.2,T=300,tail=60,sgn=-1,tol=2e-9)
        assert max(neg[-41:,-1]) < -1
        out('sign reversed retained',q)
    for q,m,work in [(3000,0,.5),(10000,0,4.)]:
        trial=run(q,m,work,tol=2e-9)
        out('fraction of barrier and reads B',q,work,trial[-1,4]>500)
        assert trial[-1,4]<1
    ref=run(3000,0,4.,gamma=0.,tol=2e-9,T=60,tail=30)
    assert ref[-1,2]==0
    out('isolated control, heat and final excess above A',ref[-1,2],round(ref[-1,1]-state(3000,'A',.2,28)[4],3))
