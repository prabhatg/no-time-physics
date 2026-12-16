"""Vacant observer limit. All divisions by the zero load are removed."""
from flint import arb as A,arb_series,ctx
ctx.prec=128
ctx.cap=2
p=A('.0086543123993')
c=p/(1-2*p)
def vacant(u):
    x=3*u*(1-u)
    v=((x/c+2-u**3).log()/3).exp()
    # (v-1)/(1-u) avoids a removable singularity at u=1
    h=(3*u/c+1+u+u*u)/(1+v+v*v)
    f=1+v*h/u
    Y=[u,v]
    J=[6*u-3,6*v-3+2*x/v+6*(v-1)]
    b=[3*c*y*y/j for y,j in zip(Y,J)]
    g=4*b[1]*f/(1+sum(b))
    D=x*(g/2-1)
    K=[3+2*D/y for y in Y]
    w=[a/j for a,j in zip(K,J)]
    L=[0,3*f]
    G=[y*y*a*(3-(4*x-2*D/a)/(3*y))+c*y**4*(4*a-1) for y,a in zip(Y,w)]
    dg=G[0]*G[1]-(c*u*u*v*v*(2*w[0]+2*w[1]-1))**2
    R=[4*a/(y*y*(k+2*l)) for k,l,y,a in zip(K,L,Y,w)]
    O=[ri*y*y for ri,y in zip(R,Y)]
    V=[o*y*l for o,y,l in zip(O,Y,L)]
    h=3*c/(4+3*c*sum(y*y*o for y,o in zip(Y,O)))
    S=[a*(9+2*D/y*(3-2*l))/(k+2*l)+3*c*y*y-h*z*z for y,a,k,l,z in zip(Y,w,K,L,V)]
    ds=S[0]*S[1]-(3*c*u*v-h*V[0]*V[1])**2
    U=[2*(1+a)/y-2*z/y**2+2*h*z*o for y,a,z,o in zip(Y,w,V,O)]
    du=U[0]*U[1]-(h*(V[0]*O[1]+V[1]*O[0]))**2
    CL=2+(2-g)/w[0]
    return [*J,*K,*w,g,G[0],S[0],ds,U[0],du],dg,CL,v*v*(x+3*v*(v-1)),x
lo=A('0.50953373109')
hi=A('0.50953373110')
assert vacant(lo)[1]<0 and vacant(hi)[1]>0
for z in [lo,hi]:
    tests,det,C,E,x=vacant(z)
    print('u,detG,C,E/p,H/m',z,det,C,E,(x/3).sqrt())
# series differentiated on overlapping closed subintervals
def cover(l,h,near):
    count=0
    pending=[(l,h)]
    while pending:
        l,h=pending.pop()
        count+=1
        # decimal endpoints are balls. union encloses their closed hull
        u=l.union(h)
        if near:
            tests,dg,C,*_=vacant(arb_series([u,A(1)]))
            good=all(a[0]>0 for a in tests) and dg[1]>0 and C[1]<0
        else:
            tests,dg,C,*_=vacant(u)
            good=all(a>0 for a in tests+[dg]) and C<A('1.991')
        if good:continue
        assert h-l>A('1e-14') and count<500000,(u,dg,C)
        mid=((l+h)/2).mid()
        pending.extend([(l,mid),(mid,h)])
    print('derivative' if near else 'interior',count)
cover(lo,A('.511'),True)
cover(A('.511'),A(1),False)
