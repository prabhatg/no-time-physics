"""Heat records as a clock for a stream of isolated single packets."""
from waves import *
def walk(tin):
    nu=1.5
    S,Z,n,w,e=scatter('wall',nu,.05)
    ext=(np.arange(len(Z))<n).astype(int)
    p=np.exp(-mu*(nu+w*Z)/np.where(ext,T,tin))
    p/=sum(p)
    joint=abs(S)**2*p
    y=ext[None,:]-ext[:,None]
    z=Z[:,None]-Z[None,:]
    avg=lambda a:np.sum(joint*a)
    h=avg(y)
    R=avg(z)/h
    V=avg((z-R*y)**2)/h
    out('Tbulk meanHeat meanJ and J per net heat count mean variance',tin,h,avg(z),R,V)
    assert h>0
    # 8 consecutive one-level passages. Recurrence for the first passage in a bounded time.
    N=8
    for t in [0,.3,1.]:
        a,b,c=[avg(np.exp(1j*t*z)*(y==k)) for k in [1,-1,0]]
        g=2*a/(1-c+np.sqrt((1-c)**2-4*a*b))
        u=np.zeros(5122,complex)
        u[0]=1
        for it in range(5120):
            if it==1024 and t==0:out("first cap survival",round(1-u[N].real,10))
            u[1:-1]=a*u[:-2]+b*u[2:]+c*u[1:-1]
        assert abs(u[N]-g**N)<1e-8
        out('phase CF real imaginary',t,u[N].real,u[N].imag)
    # Direct propagation of stopped probability and the first two raw moments.
    M=np.zeros((3,5122))
    M[0,N]=1
    for i in range(5120):
        new=np.zeros_like(M)
        new[:,0]=M[:,0]
        for k in [-1,0,1]:
            a,b,c=[avg(z**i*(y==k)) for i in range(3)]
            J=M[:,1:-1]
            new[:,1-k:5121-k]+=np.stack((a*J[0],a*J[1]+b*J[0],a*J[2]+2*b*J[1]+c*J[0]))
        M=new
    m,j,l=M[:,0]
    out('stopped by cap, J and variance',m,j,l-j*j)
    assert abs(m-1)<1e-8 and abs(j-N*R)<1e-6 and abs(l-j*j-N*V)<1e-5
if __name__=='__main__':
    walk(.375)
    walk(.50)
