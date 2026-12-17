import numpy as np
from math import sin,cos,pi,sqrt,asin
from flint import arb as A,ctx
ctx.prec=160
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=1j*np.array([[0,-1],[1,0]])
Z=np.diag([1,-1])
k=np.kron
def close(a,b):
    assert np.max(abs(a-b))<1e-11
def ket(t):return np.diag(np.exp(1j*t*np.array([1,-1])))
def phase(x):return np.diag(np.exp(-1j*x*np.diag(k(Z,Z))/4))
def observe(r):
    return np.array([np.trace(r@k(a,b)).real for a,b in [(X,X),(Z,Y),(Y,Z),(X,I),(I,X)]])
def density(v):return np.outer(v,v.conjugate())
def fmt(x):return '%.9g'%float(x)
def controls():
    # Logical input isometry in source, meter, ancillary order.
    embed=k(np.eye(4),np.array([[1],[0]]))
    gate=np.zeros((8,8))
    for i in range(8):gate[i^(i//4),i]=1
    aux=k(k(Z,Z),I)+k(k(I,Z),Z)
    plus=np.ones(4)/2
    print('angle/pi, coherent and dephased (XX ZY YZ XI IX), coherent witness')
    for x in [0,pi/12,pi/6,pi/3,pi/2]:
        erased=gate@np.diag(np.exp(-1j*x*np.diag(aux)/8))@gate@embed
        close(erased,embed@phase(x))
        r=density(phase(x)@plus)
        d=(r+k(Z,I)@r@k(Z,I))/2
        v=observe(r)
        close(v,np.array([1,sin(x/2),sin(x/2),cos(x/2),cos(x/2)]))
        close(observe(d),np.array([0,sin(x/2),0,0,cos(x/2)]))
        close(observe(density(plus)),np.array([1,0,0,1,1]))
        print(*map(fmt,[x/pi,*v,*observe(d),v[0]+abs(v[1])]))
        # Pre-correlated input in the meter Z basis can fake a larger angle.
        rr=k(density(np.ones(2)/sqrt(2)),I/2)
        fake=phase(x/2)@rr@phase(x/2).conj().T
        swapped=(fake+k(I,X)@fake@k(I,X))/2
        out=lambda a:observe(phase(x/2)@a@phase(x/2).conj().T)[2]
        close(out(fake),sin(x/2))
        close(out(swapped),cos(x/4)*sin(x/4))
        print('precorrelation YZ before and after twirl',fmt(out(fake)),fmt(out(swapped)))
    # Arbitrary mixed source-hidden correlations, noncommuting U_m, test by explicit partial trace.
    for j in range(1,16):
        q=np.arange(1,17).reshape(4,4)
        f=np.sin(j*q)+1j*np.cos(q**2/(1+j))
        r=f@f.conj().T
        r=r/np.trace(r)
        tr=lambda a:np.trace(a.reshape(2,2,2,2),axis1=1,axis2=3)
        for m in (1,-1):
            h=cos(j)*I+1j*sin(j)*(X if m==1 else Y)
            z=ket(-m*pi/12)
            u=k(z,h)
            close(tr(u@r@u.conj().T),z@tr(r)@z.conj().T)
    print('30 correlated reductions passed')
def reciprocal():
    print('U,V,alpha/pi,minimum beta/pi,hidden h,commutator product')
    for U in [0,.5,.9,.99,1]:
        for V in [0,.5,.9,.99,1]:
            for alpha in [pi/24,pi/12,pi/6,pi/4]:
                a=cos(alpha); s=sin(alpha)
                L=sqrt(1-U*U*a*a)
                h=np.arccos(U*a)/2
                b=asin(1 if U==V==1 else min(1,V*s/L))
                z=U*s/L
                y2=0 if abs(cos(b))<1e-7 else V*a*(1-U**2)/(L**2*cos(b))
                x2=1-z*z-y2*y2
                assert x2>=-1e-11
                y=np.array([sqrt((1+z)/2),(sqrt(max(0,x2))+1j*y2)/sqrt(2*(1+z))])
                x=Y@y
                W=cos(b)*I+1j*sin(b)*X
                close(x.conj()@ket(2*h)@x,U*np.exp(-1j*alpha))
                close(y.conj()@ket(2*h)@y,U*np.exp(1j*alpha))
                for m in [-1,1]:
                    close(x.conj()@ket(-m*h)@W@ket(m*h)@y,V*np.exp(1j*m*alpha))
                close(sin(b)*sin(2*h),V*s)
                print(*map(fmt,[U,V,alpha/pi,b/pi,h,sin(b)*sin(2*h)]))
def precision():
    # One balanced random meter bit and separate source X,Y trials.
    x=A.pi()/6
    print('visibility eta N, S lower, energy lower B/E at half G, relative angle radius, reject 0,.25,.5,1,2; 1%')
    for w in ['1','.99','.9','.5']:
        for f in ['1','.8']:
            for m in [4,6,8]:
                n=10**m
                v=A(w); eta=A(f)
                e=(2*A(80).log()/n).sqrt()/eta
                # union over two means: Pr(error>e) <= 4 exp(-N (eta e)^2/2)
                # Planning guarantee on the lower confidence limit: subtract e twice.
                lo=v*x.sin()-2*e
                assert lo>0
                minB=2*lo.asin()/x-1
                rel=(A(2).sqrt()*e/v).asin()/x
                print(w,f,n,*map(fmt,[lo,minB,rel]),*[int(minB>A(b)) for b in ['0','.25','.5','1','2']],int(rel<A('.01')))
    # p=Pr(positive signed Y). with loss η, spoof shift to ideal Y at half G
    p=(1+(x/2).sin())/2
    q=(1+x.sin())/2
    for f in ['.8','.9']:
        ep=A(f)*q/p
        en=A(f)*(1-q)/(1-p)
        print('selective retention',f,fmt(ep),fmt(en),ep<=1 and en<=1)
    # Fisher information for x with visibility nuisance. N shots per setting.
    for v in [.99,.9,.5]:
        c,s=cos(pi/6),sin(pi/6)
        J=np.array([[-v*s,c],[v*c,s]])
        F=J.T@np.diag([.8/(1-(v*c)**2),.8/(1-(v*s)**2)])@J
        print('profile information x per pair, eta=.8',v,fmt(1/np.linalg.inv(F)[0,0]))
controls()
reciprocal()
precision()
