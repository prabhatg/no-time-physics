from scores import *
from vertex import vertex,static
ctx.prec=184
def ask(x,y,eps='1e-26'):
    assert abs(x-y)<A(eps) and (x-y).contains(0),(x,y)
def inner(x,y):return (x.transpose()*y)[0,0]
def ticks(*lst):return [j for x in lst for j in tick(x)]
def contraction(i,j,mu):
    p,E,F,h,X,B,u,f,_,_=i
    q,G,H,k,Y,L,v,g,_,_=j
    m=dot(X,Y);w=dot(B,L);l=dot(X,L);o=dot(B,Y)
    wedge=m*w-l*o
    def T(a,b):return dot(a,b)-a[3]*b[3]
    spin=m*T(B,L)-l*T(B,Y)-o*T(X,L)+w*T(X,Y)
    R=(h*k+dot(u,v)+wedge)/4
    J=-(3*(h*k-dot(u,v)+wedge)+2*(T(u,v)-spin))/4
    K=sub(p,q)
    d=dot(K,K)+mu*mu
    a=E-G;b=F-H
    assert d>a*a and d>b*b
    return -f*g*(R-J)*(1/(d-a*a)+1/(d-b*b))/(16*(h*k).sqrt())

def build(n,N,M,P,omit):
    states=modes(n,N,A(P),A(0),A(2))
    size=len(states)
    V=arb_mat(size,size)
    D=arb_mat(size,size)
    f=arb_mat(size,1)
    for i,group in enumerate(states):
        e=group[0]
        D[i,i]=e[1]+e[2]
        f[i,0]=e[7]*(e[3]*len(group)).sqrt()
        for j in range(i+1):
            other=states[j]
            z=sum((contraction(e,x,1/A(M)) for x in other if not omit or e is not x),A(0))
            V[i,j]=V[j,i]=z*(A(len(group))/len(other)).sqrt()
    return D,V,f

def match(n,N,M,P,omit):
    D,V,f=build(n,N,M,P,omit)
    size=f.nrows()
    B=size//n
    df=arb_mat(size,1)
    blocks=[]
    ss=[]
    for r in range(n):
        I=range(r*B,(r+1)*B)
        E=D[r*B,r*B]
        b=c=d=A(0)
        radius=2*(A(2*r+1)/(2*n))**2
        h,im=vertex(M,radius)
        for i in I:
            b+=2*E*f[i,0]**2
            for j in range(size):
                a=f[i,0]*V[i,j]*f[j,0]
                if j in I:
                    ask(E,D[j,j])
                    c+=2*a
                    d-=4*E*E*a
                    blocks.append(2*E*V[i,j])
                else:c+=4*E*a/(E-D[j,j])
        u=h-c/(2*b)
        for i in I:df[i,0]=u*f[i,0]
        ss.append((E*E-P**2,b,c,d,h,u))
    trace=sum(v*v for v in V.entries())
    return D,V,f,df,ss,blocks,trace

def direct(D,V,f,df,E):
    b=d=l=u=A(0)
    for s in (1,-1):
        den=[D[i,i]-s*E for i in range(f.nrows())]
        y=arb_mat([[f[i,0]/e] for i,e in enumerate(den)])
        w=arb_mat([[y[i,0]/e] for i,e in enumerate(den)])
        b+=inner(y,f)
        d+=s*inner(y,y)/(2*E)
        l+=2*inner(y,df)-inner(y,V*y)
        u+=s*(inner(w,df)-inner(w,V*y))/E
    return b,d,l,u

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

def test(n,N,M,omit,Ps):
    params=n,N,M,omit
    refs={}
    for P in [0]+Ps:
        D,V,f,df,ss,blocks,trace=match(*params[:3],P,omit)
        H=D+V
        if not P:base,grid,t0=ss,blocks,trace
        largest=A(0)
        for a,b in zip(blocks,grid):
            ask(a,b)
            if abs(a-b).upper()>largest:largest=abs(a-b).upper()
        if P:
            assert abs(trace-t0)>A('1e-20')
            print('trace',*params,P,len(blocks),*ticks(trace-t0))
        for r,((a,b,c,d,h,u),(A0,B0,C0,D0,H0,U0)) in enumerate(zip(ss,base)):
            ask(a,A0);ask(b,B0);ask(d,D0)
            ask(c+2*b*u,2*b*h)
            print('shell',*params,P,r,*ticks(b,c,d,h,u,(d-D0)/b))
        for adj in [0,1]:
            g=f+df*adj
            for tag in [150,199]:
                m=A(tag)/100
                E=(m*m+P*P).sqrt()
                x=m*m
                b,d,l,u=direct(D,V,f,df*adj,E)
                def simple(c,b,h):return 2*b*h if adj else c
                ask(l,sum(simple(c,k,h)/(a-x)+t/(a-x)**2 for a,k,c,t,h,v in ss))
                ask(u,sum(simple(c,k,h)/(a-x)**2+2*t/(a-x)**3 for a,k,c,t,h,v in ss))
                j=sum(2*k/(a-x)**3 for a,k,*_ in ss)
                if not P:
                    cost,res=solve(H,g,m)
                    refs[adj,tag]=b,d,l,u,cost,res
                    print("cal",*params,adj,tag,*ticks(cost,res))
                    continue
                br,dr,lr,ur,cost,res=refs[adj,tag]
                ask(b,br);ask(d,dr)
                X=(lr-l)/d
                T=(4+A(P)**2).sqrt()
                S=-X/(2*E*(T-E))
                R=(ur-u-j*X)/d
                if adj:
                    assert abs(S)<A('1e-18') and abs(R)<A('1e-18')
                Q=pole_energy(H,g,cost,True)
                bq,rq=solve(H,g,Q)
                assert bq.contains(cost) and Q<T
                gap=(T-Q)/(T-E)-1
                residue=res/rq-1
                ward=(Q*Q-E*E)/P**2
                assert abs(gap)<A('.01') or abs(gap)>A('.01')
                assert abs(residue)<A('.01') or abs(residue)>A('.01')
                print("score",*params,P,adj,tag,*ticks(S,R,T,Q,gap,residue,ward),int(abs(gap)<A('.01')),int(abs(residue)<A('.01')),flush=True)
if __name__=='__main__':
    test(10,26,2,0,[1,2,3,4])
    for params in [(10,26,2,1),(6,14,2,0),(14,26,2,0),(10,26,4,0),(10,26,8,0)]:
        test(*params,[2,4])
