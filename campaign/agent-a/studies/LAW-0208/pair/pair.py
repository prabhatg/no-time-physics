from scores import *
from vertex import vertex,static,integral
ctx.prec=192
z0=sum((s+4*d)*(A(v)/64).expint(1)/3 for v,s,d in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)])
q=16*A.pi()**2/z0
def ask(x,y,eps='1e-22'):
    assert abs(x-y)<A(eps) and (x-y).contains(0),(x,y)
def inner(x,y):return (x.transpose()*y)[0,0]
def ticks(*lst):return [j for x in lst for j in tick(x)]
def bubble(x):
    a=1+4/x
    r=a.sqrt()
    return q/(4*A.pi()**2)*((1-a/3)*(r*(1/r).atanh()-1)+A(1)/9)
def prop(x,M,zero):
    if zero:x=A(0)
    else:assert x>0
    g=1/(x+A(1)/(M*M))+1/(16*(x+1))
    return g,A(0) if zero else x*g*g*bubble(x)
def contraction(i,j,M):
    p,E,F,h,X,B,u,f,_,_=i
    w0,G,H,k,Y,L,v,g,_,_=j
    m=dot(X,Y);w=dot(B,L);l=dot(X,L);o=dot(B,Y)
    wedge=m*w-l*o
    def T(a,b):return dot(a,b)-a[3]*b[3]
    spin=m*T(B,L)-l*T(B,Y)-o*T(X,L)+w*T(X,Y)
    R=(h*k+dot(u,v)+wedge)/4
    J=-(3*(h*k-dot(u,v)+wedge)+2*(T(u,v)-spin))/4
    d=norm(sub(p,w0))
    a=E-G;b=F-H
    a1,a2=prop(d-a*a,M,i is j)
    b1,b2=prop(d-b*b,M,i is j)
    c=-q*f*g*(R-J)/(2*(h*k).sqrt())
    return c*(a1+b1),c*(a2+b2)
def build(n,N,M,P):
    states=modes(n,N,A(P),A(0),A(2))
    size=len(states)
    V,W,D=[arb_mat(size,size) for _ in range(3)]
    f=arb_mat(size,1)
    for i,group in enumerate(states):
        e=group[0]
        D[i,i]=e[1]+e[2]
        f[i,0]=e[7]*(e[3]*len(group)).sqrt()
        for j in range(i+1):
            other=states[j]
            vals=[contraction(e,x,M) for x in other]
            r=(A(len(group))/len(other)).sqrt()
            V[i,j]=V[j,i]=sum(x[0] for x in vals)*r
            W[i,j]=W[j,i]=sum(x[1] for x in vals)*r
    return D,V,W,f
@lru_cache(None)
def mixed(M,n,i):
    r=2*(A(2*i+1)/(2*n))**2
    return tuple(8*q*(a+b/16) for a,b in zip(vertex(M,r),vertex(1,r)))
def tr(A0):return sum(A0[i,i] for i in range(A0.nrows()))
def norm2(A0):return sum(a*a for a in A0.entries())
def comm(A0,B):return A0*B-B*A0
def solve(H,f,E):
    b=r=A(0)
    for s in (1,-1):
        W=arb_mat(H)
        for i in range(f.nrows()):W[i,i]-=s*E
        spd(W)
        y=W.solve(f)
        b+=inner(f,y)
        r+=s*inner(y,y)/(2*E)
    assert r>0
    return b,r
def linear(D,V,W,f,g,h,E):
    b=d=j=l=u=m=v=A(0)
    for sign in (1,-1):
        den=[D[i,i]-sign*E for i in range(f.nrows())]
        def res(y):return arb_mat([[y[i,0]/a] for i,a in enumerate(den)])
        y=res(f);yp=res(y)
        factor=sign/(2*E)
        b+=inner(f,y)
        d+=factor*inner(y,y)
        j+=sum(4*D[i,i]*f[i,0]*f[i,0]/(D[i,i]*D[i,i]-E*E)**3 for i in range(f.nrows()))/2
        l+=inner(y,2*g-V*y)
        u+=2*factor*inner(yp,g-V*y)
        a=g-V*y
        w=res(a)
        m+=inner(a,w)+inner(y,2*h-W*y)
        v+=factor*(inner(w,w)+2*inner(yp,h-W*y-V*w))
    return b,d,j,l,u,m,v
def decomposition(D,V,W,f,n,M,rest):
    z=D.nrows()
    length=z//n
    def block(X):
        A0=arb_mat(z,z)
        for i in range(z):
            for j in range(i//length*length,(i//length+1)*length):A0[i,j]=X[i,j]
        return A0
    def off(X):
        A0=arb_mat(z,z)
        for i in range(z):
            for j in range(i):
                if i//length!=j//length:
                    a=X[i,j]/(D[j,j]-D[i,i])
                    A0[i,j]=a;A0[j,i]=-a
        return A0
    Vd=block(V);K=off(V)
    R=W+comm(V+Vd,K)*(A(1)/2)
    L=off(R)
    Rd=block(R)
    U=2*D*Vd
    B=Vd*Vd+2*D*Rd
    Bpol=2*D*block(W)
    if rest is None:
        rest=(U,B,Bpol)
    U0,B0,Q0=rest
    for x in (U-U0).entries()+(Bpol-Q0).entries():ask(x,A(0))
    inv=arb_mat(z,z)
    for i in range(z):inv[i,i]=1/(2*D[i,i])
    delta=inv*(B0-B)
    for x in (delta-delta.transpose()).entries():ask(x,A(0))
    ask(tr(B),tr(V*V+2*D*W))
    amp=arb_mat(z,z);imag=arb_mat(z,z);rad=arb_mat(z,1)
    for r in range(n):
        a,b=mixed(M,n,r)
        for i in range(r*length,(r+1)*length):
            amp[i,i]=a;imag[i,i]=b*b/2
    G=inv*Vd
    base=(amp-G)*f
    aligned=base+K*f
    for r in range(n):
        I=range(r*length,(r+1)*length)
        projection=sum(f[j,0]*aligned[j,0] for j in I)/sum(f[j,0]**2 for j in I)
        for i in I:rad[i,0]=f[i,0]*projection
    second=(imag+G*G*(A(3)/2)-amp*G-inv*(Rd+delta))*f+K*base+(K*K*(A(1)/2)+L)*f
    return rest,rad,aligned,second,delta,B-B0,length
def test(n,N,M,Ps):
    refs={}
    rest=None
    params=n,N,M
    for P in [0]+Ps:
        D,V,W,f=build(n,N,M,P)
        rest,rad,g,h,delta,X,width=decomposition(D,V,W,f,n,M,rest)
        print('trace',*params,P,*ticks(tr(X),(norm2(X).sqrt() if P else A(0)),norm2(rad-g).sqrt(),tr(2*D*W)),flush=True)
        for i in range(n):
            ids=range(i*width,(i+1)*width)
            print('shell',*params,P,i,*ticks(sum(X[j,j] for j in ids),sum(X[j,k]*X[j,k] for j in ids for k in ids).sqrt() if P else A(0),*mixed(M,n,i)))
        for key,df,d2,upd in [('bare',0*f,0*f,0*V),('rad',rad,0*f,0*V),('ang',g,0*f,0*V),('ward',g,h,delta)]:
            H=D+V+W+upd
            src=f+df+d2
            for tag in (150,199):
                m=A(tag)/100
                E=(m*m+P*P).sqrt()
                b,d,j,l,u,m2,v=linear(D,V,W+upd,f,df,d2,E)
                idx=key,tag
                if not P:
                    try:cost,res=solve(H,src,m)
                    except np.linalg.LinAlgError:
                        print('no-rest',*params,key,tag);cost=res=None
                    refs[idx]=b,d,j,l,u,m2,v,cost,res
                    if cost is not None:print('cal',*params,key,tag,*ticks(cost,res))
                    continue
                b0,d0,j0,l0,u0,n0,v0,cost,res=refs[idx]
                ask(b,b0);ask(d,d0);ask(j,j0)
                T=(4+A(P)**2).sqrt()
                Y=(l0-l)/d
                Z=(n0-m2)/d
                slope=-Y/(2*E*(T-E))
                R1=(u0-u-j*Y)/d
                S2=-Z/(2*E*(T-E))
                R2=(v0-v-j*Z)/d
                if key=='bare':S2=R2=A(0)
                else:ask(slope,A(0),'1e-18');ask(R1,A(0),'1e-18')
                if key=='ward':ask(S2,A(0),'1e-18');ask(R2,A(0),'1e-18')
                print('coeff',*params,P,key,tag,*ticks(slope,R1,S2,R2))
                if cost is None:continue
                try:Q=pole_energy(H,src,cost,True)
                except (np.linalg.LinAlgError,ValueError) as e:
                    print('unresolved',*params,P,key,tag,type(e).__name__);continue
                bq,rq=solve(H,src,Q)
                assert bq.contains(cost)
                gap=(T-Q)/(T-E)-1
                residue=res/rq-1
                for y in [gap,residue]:assert abs(y)<A('.01') or abs(y)>A('.01')
                print('score',*params,P,key,tag,*ticks(Q,gap,residue,(Q*Q-E*E)/P**2),int(abs(gap)<A('.01')),int(abs(residue)<A('.01')),flush=True)
if __name__=='__main__':
    import sys
    print('z0 q',*ticks(z0,q))
    if len(sys.argv)==1:
        for M in [2,4]:test(10,26,M,[1,2,3,4,5,6])
    else:
        for n,N,M in [(6,14,2),(14,26,2),(10,26,8),(10,26,16)]:test(n,N,M,[6])
