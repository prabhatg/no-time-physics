from flint import arb as A,arb_series as S,ctx
from envelope import p,c
ctx.cap=2
def vals(u,j):
    x=u*(j+9-12*u)/2
    V=x/c+2-u**3
    v=(V.log()/3).exp()
    k=12*v-9+2*x/v
    K=j*k+3*c*(v*v*j+u*u*k)
    d=(x+6*c)*j*k-9*c*(u**3*k+V*j)
    m=3*k+9*c*v*v+(x+6*c)*k/u-9*c*V/u
    n=3*j+9*c*u*u+(x+6*c)*j/v-9*c*u**3/v
    g=m*(4*u-2*x/(3*u)+4*c*u*u)-(1+c*u*u)*K
    h=n*(4*v-2*x/(3*v)+4*c*v*v)-(1+c*v*v)*K
    det=g*h-(c*u*v*(2*m+2*n-K))**2
    return 2-d/(x*m),det,2-d/(x*n),x,[v-1,j,k,K,m,n,g,h]
def check(u,j):
    f,d,*_=vals(S([u,1]),S([j,0]))
    g,e,*_=vals(S([u,0]),S([j,1]))
    return [f[1],g[1],d[1],e[1],f[1]+6*g[1]]
if __name__=='__main__':
    u=A('.509434').union(A('.509634'))
    j=A('.057202').union(A('.057402'))
    a,b,d,e,h=check(u,j)
    assert a>0 and b<0 and d>0 and e>0 and h<0
    assert vals(u,j)[2]<A('1.99')
    print('active corner partials C_u, C_j, determinant_u, determinant_j, derivative along j=6u-3')
    print(*[str(t) for t in (a,b,d,e,h)])
    l=A('.50953373109')
    r=A('.50953373110')
    assert vals(l,6*l-3)[1]<0 and vals(r,6*r-3)[1]>0
    for _ in range(35):
        t=((l+r)/2).mid()
        if vals(t,6*t-3)[1]<0:l=t
        else:
            assert vals(t,6*t-3)[1]>0
            r=t
    z=l.union(r)
    C,d,Cr,x,checks=vals(z,6*z-3)
    assert all(q>0 for q in checks)
    print('u C_L H/m',z,C,(x/3).sqrt())
    assert C>A('1.99177230513') and C<A('1.99177230515')
