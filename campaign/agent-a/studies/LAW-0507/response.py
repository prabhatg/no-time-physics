"""Axial fixed-background transverse response by differentiating the positive square root."""
from links import np,g
from math import log,pi,sin
from itertools import product
def dagger(A):return A.conj().transpose(0,2,1)
I=np.eye(4)
def tr(A):return A.trace(axis1=1,axis2=2).real
def calc(k,q,m):
    a,b=1+m/2,1-m/2
    def free(t):
        p=k.copy()
        p[:,0]+=t
        W=3-np.cos(p).sum(axis=1)
        s=np.sin(p)
        B=W[:,None,None]*I+1j*(s@g.reshape(4,-1)).reshape(-1,4,4)
        E=np.sqrt(W**2+(s**2).sum(axis=1))[:,None,None]
        A=dagger(B)
        return B,E,A/E**2,(a*E*I+b*A)/((a*E+b*W[:,None,None])**2+b*b*(s*s).sum(axis=1)[:,None,None])
    P,r,F,S=free(0.)
    K,h,G,T=free(q)
    y=k[:,1,None,None]
    V=I*np.sin(y)+1j*g[1]*np.cos(y)
    W=(I*np.cos(y)-1j*g[1]*np.sin(y))/2
    J=(dagger(P)@V+dagger(V)@K)/(r+h)
    R=(dagger(P)@W+dagger(W)@P+I-J@dagger(J))/(2*r)
    wil=tr(F@V@G@V-2*F@W)
    full=tr(S@(a*J+b*V)@T@(a*dagger(J)+b*V)-2*S@(a*R+b*W))
    return np.array([wil,full])
def avg(L,q,m):
    k=pi*(1+2*np.arange(L//2))/L
    x=np.array(list(product(np.r_[k,-k],k,k,k)))
    return sum(calc(a,q,m).sum(axis=1) for a in np.array_split(x,len(x)//1600+1))/len(x)
def response():
    print('L m q/pi K_overlap K_B K_full')
    for L in (16,24,32):
        for m in [0.,.1]:
            for j in [1,2,3,4]:
                q=pi*j/4
                z,w=avg(L,q,m)/(4*sin(q/2)**2)
                print('%d %.3g %.2f %.10g %.10g %.10g'%(L,m,j/4,w-z,z,w),flush=True)
                if L==32 and j==4:
                    assert abs(w-z-(-.013819 if not m else -.013719))<3e-6
                    assert abs(z-.0538915)<2e-6
    for L in [16,24,32]:
        # derivative of the heavy Wilson determinant by independent analytically integrated vertex
        k=pi*(1+2*np.arange(L//2))/L
        p=np.array(list(product(k,repeat=4)))
        c=np.cos(p)
        s=np.sin(p)
        W=3-c.sum(axis=1)
        R=W**2+(s**2).sum(axis=1)
        u=s[:,0]*s[:,1]*(2*(W+c[:,0])*(W+c[:,1])/R-1)
        K=np.mean(2*(1-2*u*u)/R**2)
        print("K_B(0)",L,'%.11g'%K)
    C=-2*(-.01161402+.01893460)-5/(36*pi**2)
    print('finite constants overlap %.9g full %.9g'%(C,C+K))
    for name,thresholds in [('electron',[(.000510999,1)]),('visible',list(zip([.000511,.10566,1.777,.0022,.0047,.095,1.27,4.18,172.7],[1,1,1,4/3,1/3,1/3,4/3,1/3,4/3])))]:
        L=1.22089e19
        v=sum(w*log(L/t)/(6*pi*pi) for t,w in thresholds)
        weights=sum(w for _,w in thresholds)
        for mode,c0 in [('overlap',C),('full',C+K)]:
            a=4*pi*(v+c0*weights)
            print(name,mode,'inverse %.9g X_tree %.9g excess_log_weight24 %.9g'%(a,3/(16*a**2),a+24*2*log(1/7.933752193e-6)/(3*pi)))
if __name__=='__main__':response()
