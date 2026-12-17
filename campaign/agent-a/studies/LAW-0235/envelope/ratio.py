from flint import arb as A,ctx
ctx.prec=128
p=A('.0086543123993')
c=p/(1-2*p)
def calc(d,ratio):
    v=1+d
    def eq(z,d):
        v=1+d;u=1+z*d
        x=c*(z*(1+u+u*u)+1+v+v*v)
        return (u*u-ratio*v*v)*x+3*(z*u**3-ratio*v**3),2*d*u*x+(u*u-ratio*v*v)*3*c*u*u+3*u*u*(1+4*z*d)
    z=ratio.mid()
    for _ in range(12):
        f,j=eq(z,d.mid())
        z=(z-f/j).mid()
    rad=abs(eq(z,d)[0]/eq(z,d)[1]).upper()*2+A('1e-24')
    I=z+A(0,rad)
    J=eq(I,d)[1]
    if not J>0 or not (1+I*d)>A(".64"):return None
    Z=z-eq(z,d)[0]/J
    if not I.contains_interior(Z):return None
    u=1+Z*d
    Y=[u,v]
    x=c*(Z*(1+u+u*u)+1+v+v*v)
    # x is 3H²/d, g = -x_actual'/x_actual
    t=[ratio*(v/u)**2*(x+3*v),x+3*v]
    J=[6*y-3+2*d*l/y for y,l in zip(Y,t)]
    b=[3*c*y*y/j for y,j in zip(Y,J)]
    g=4*sum(bi*ti for bi,ti in zip(b,t))/(x*(1+sum(b)))
    D=d*x*(g/2-1)
    w=[1+d*(g*x-4*l)/(j*y) for y,j,l in zip(Y,J,t)]
    L=[3*l/x for l in t]
    if not all(a>0 for a in J+w+L+[x,g]):return None
    # monotonicity of E/p along d from y_R' < 0
    if not (4*t[1]-g*x)>0:return None
    K=[3+2*D/y for y in Y]
    if not all(a>0 for a in K):return None
    G=[y*y*a*(3-(4*d*x-2*D/a)/(3*y))+c*y**4*(4*a-1) for y,a in zip(Y,w)]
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
    return [G[0],dg,S[0],ds,U[0],du], [d*v*v*t[1]*(1+ratio),((d*x/3).nonnegative_part()).sqrt(),CL,2+(2-g)/w[1],w[0],w[1]]
# Verify the nonzero ratio 1:10000 on a connected interval, using LAW-0233's
# interval Newton code with positive derivative, u>.64 and t_L via the load ratio.
if __name__=='__main__':
    ratio=A('0.0001')
    for d in ['3.81940','3.81942']:
        tests,vals=calc(A(d),ratio)
        print('load H C_L',*vals[:3])
    _,vals=calc(A('3.81940').union(A('3.81942')),ratio)
    print('bracket H, C_L',vals[1],vals[2])
    assert vals[1]>A('.568') and vals[2]>A('1.628')
    pending=[(A(0),A('3.82'))]
    count=0
    while pending:
        l,h=pending.pop()
        count+=1
        res=calc(l.union(h),ratio)
        if res and all(a>0 for a in res[0]):continue
        assert count<200000 and h-l>A('1e-12'),(count,l,h,res)
        t=((l+h)/2).mid()
        pending.extend([(l,t),(t,h)])
    print('intervals visited',count)
