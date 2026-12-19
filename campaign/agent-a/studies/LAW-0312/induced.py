"""One complex eigenphase in the representation of the holonomy."""
import numpy as np
from flint import arb as A,arb_mat as M,ctx
from math import pi,sqrt
ctx.prec=304
def show(*xs):print(*(x.str(10) if isinstance(x,A) else format(x,'.10g') if isinstance(x,float) else x for x in xs))
D=A(6).sqrt()/4;c=A(6).sqrt()/(2*A.pi());a0=A.pi()/24
b0=-1/(4*A(6).sqrt()*a0)*((A(1).digamma()-a0.log())/4-A(2).log()-(A(1).digamma()+A(2).digamma())/2)
U=((b0-D)/c).exp()
p=3/(2*A.pi()*A(6).sqrt()*16);q=4*p/3
a=U*p;b=U*q
s=2*p+4*q;u=s-c*(1-U*s).log()
show('D U p q a b u ratio contraction',D,U,p,q,a,b,u,a+b/a,D**2-3*D*u-2*u*u)
assert a+b/a<2 and u<D and D**2>3*D*u+2*u*u
B=[A(0),a]
for i in range(2,14):
    B.append((a*a+2*b)/2 if i==2 else (a*(i-1)*B[-1]+b*(i-2)*B[-2])/i)
v=[B[j]*c+(p if j==1 else q if j==2 else 0) for j in range(len(B))]
assert all(v[i+1]<2*v[i] for i in range(1,13))
def setup(m,n):
    N=m+n
    arms=[[0]+list(range(1,m))+[N-1],[0]+list(range(m,N-1))+[N-1]]
    R=M(N-1,N-1)
    for i in range(N-1):R[i,i]=D
    left=[]
    for w in arms:
        r=M(1,N-1)
        for i in range(1,len(w)):
            for j in range(i):
                z=v[i-j]
                if j==0 and i==2 and i==len(w)-1:z=c*a*a/2
                if i==len(w)-1:r[0,w[j]]=(-1)**(i+1)*z
                else:R[w[i],w[j]]=-z
        left.append(r)
    return arms,R,*left
def direct(arms,phase):
    N=1+arms[0][-1];X=np.zeros((N,N));I=np.eye(N)
    for k,w in enumerate(arms):
        for i in range(1,len(w)):
            y=phase if k and i==len(w)-1 else 1
            X[w[i],w[i-1]]=float(p)*y
            if i>=2 and (i!=2 or i<len(w)-1):X[w[i],w[i-2]]=-float(q)*y
    G=float(D)*I+X
    for j in range(1,N):
        G+=(-1)**(j+1)*float(c)*float(U)**j/j*np.linalg.matrix_power(X,j)
    return G
for m in range(2,13):
    for n in range(2,13):
        arms,R,l,r=setup(m,n)
        N=m+n
        H=R.transpose()*R
        I=M(N-1,N-1)
        for i in range(N-1):I[i,i]=1
        P,Q=[direct(arms,z) for z in (1,-1)]
        for t in [A(1)/100,A(1),A(100)]:
            inv=(I+H*t).inv()
            C=1+t*(D*D+(l*inv*l.transpose())[0,0]+(r*inv*r.transpose())[0,0])
            E=2*t*(l*inv*r.transpose())[0,0]
            contrast=E/C
            bound=2*(u/D)**2*2**(-N)
            assert (-1)**N*contrast>0 and abs(contrast)<bound
            def ev(G,t):return np.linalg.slogdet(np.eye(N)+float(t)*G.T@G)[1]
            d=np.tanh((ev(P,t)-ev(Q,t))/2)
            h=np.tanh((ev(np.linalg.inv(P),1/t)-ev(np.linalg.inv(Q),1/t))/2)
            assert max(abs(d-float(contrast)),abs(h-float(contrast)))<1e-10
            show('cycle',m,n,float(t),contrast,bound,d,h,int(abs(float(contrast))<1e-13))
# Massive graph Laplacian with unit edge hopping, mass squared one
for N in [4,5,9,24]:
    L=3*np.eye(N)-np.eye(N,k=1)-np.eye(N,k=-1)
    determinants=[]
    for z in [1,-1]:
        L[0,-1]=L[-1,0]=-z
        determinants.append(round(np.linalg.det(L)))
    assert determinants[1]-determinants[0]==4
    show('Laplacian cycle flat opposite',N,*determinants)
