"""Active affine tags and an independent cadence challenge. Synthetic means only."""
from flint import arb as R,acb as C,ctx
ctx.prec=256
exp=lambda x:x.exp()
eps=R(2).sqrt()/10**11
x=R('.6')
h=R('.1')
ell=R('.0003')
s=R(2).sqrt()*x/10**6
P=x.cos()
slope=-x*x.sin()
rates=[s,(R(2)/9)*s]
def show(k,*z):print(k,*[y.str(11) for y in z])
def aperture(a,b,i,j,left,right,post):
    def point(t,id):
        y=ell*id*(b if post else 1)
        if not post:return t,t/2,y
        u=2*rates[id]
        m=(a if not id else 1)
        V=(exp(u)-1)/(2*u)+m*m*exp(u)*t/2
        B=P+t*slope
        return t,V+B*slope*y*y/2,B*y
    A=point(left,i)
    B=point(right,j)
    dt,dv,dx=[p-q for p,q in zip(B,A)]
    return 2*dt*dv-dx*dx
def threshold(square,delta,step):
    def test(z):
        L=square+2*delta*z*step
        assert L>0 or L<0, (L,square,delta,z,step)
        return L>0
    lo,hi=-2**34,0
    assert not test(lo) and test(hi)
    while hi-lo>1:
        mid=(lo+hi)//2
        if test(mid):hi=mid
        else:lo=mid
    return R(lo).union(R(hi))
def row(a,b,l,r,post=True,step=eps):
    vals=[aperture(a,b,i,j,l,r,post) for i,j in ((0,0),(1,1),(0,1),(1,0))]
    if a==1 and b==1 and l==0 and post and (r-h).contains(0):
        show('one-way squares',vals[0]-vals[2],vals[1]-vals[3])
        assert vals[0]>vals[2] and vals[1]<vals[3]
    U,V,W,X=[threshold(y,r-l,step) for y in vals]
    print('bracket lows',*[int(z.mid().floor().unique_fmpz()) for z in (U,V,W,X)])
    return -U,W+X-U-V
def infer(a,b,step=eps):
    base,J=row(a,b,R(0),h,False)
    t,M=row(a,b,R(0),h,True,step)
    _,N=row(a,b,h,2*h,True,step)
    _,O=row(a,b,R(0),2*h,True,step)
    return (t/base).sqrt(),(M*N/(2*O*J)).sqrt()
k=R('.75');v=R('.88');d=R('.8');r=R('.85')
probe=2*R.pi()
def ph(t):return C(0,t).exp()
def field(w,y):
    diff=(w/v)**2-k*k
    return (ph(y*diff.sqrt()) if diff>0 else C(exp(-y*(-diff).sqrt())))/y
def contrast(d,f,driver=field):
    def mag(w):return abs(driver(w,r)/driver(w,r+d))**2
    return (mag(R(0))/mag(f)).log()/2
train=contrast(d,R('1.4'))
for a,b in [(1,1),(R('1.04'),1),(1,R('1.05')),(R('1.04'),R('1.05'))]:
    T,D=infer(a,b)
    actual=b*(P+h*slope)
    show('setting a b T D',R(a),R(b),T,D)
    assert abs(T/(a*exp(s))-1)<R('1e-7')
    assert abs(D/actual-1)<R('.001')
    if a==1 and b==1:T0,D0=T,D
    assert (T/T0>R('1.02'))==(a>1)
    assert (D/D0>R('1.025'))==(b>1)
    forecast=train*D
    truth=contrast(actual*d,probe)
    show('predicted actual abs.error',forecast,truth,abs(forecast-truth))
    assert abs(forecast-truth)<R('.002') and forecast>R('.4')
    err=R(0,'.01')
    noisy=(train+err)*D
    assert noisy.overlaps(truth+err) and noisy>err
T,D=infer(1,1,eps*R('1.05'))
show('varying affine step ratios',T/T0,D/D0)
assert T/T0<R('.99') and D/D0<R('.99')
# Lagrange construction at both signs via ascending powers.
def fit(y,spacing,tones):
    z=[ph(w*spacing) for w in tones]
    target=[field(abs(w),y) if w>=0 else field(-w,y).conjugate() for w in tones]
    h=[C(0)]*len(z)
    for i in range(len(z)):
        c=[target[i]/ph(y*tones[i])]
        for j in range(len(z)):
            if j==i:continue
            new=[C(0)]*(1+len(c))
            for l,d0 in enumerate(c):
                m=d0/(z[i]-z[j])
                new[l]-=m*z[j]
                new[l+1]+=m
            c=new
        h=[a+b for a,b in zip(h,c)]
    assert all(abs(q.imag)<R('1e-50') for q in h)
    def eval_at(w):
        return sum(ph(w*(y+j*spacing))*q.real for j,q in enumerate(h))
    for w,g in zip(tones,target):
        assert abs(eval_at(w)-g)<R('1e-48')
    return eval_at
dpost=d*(P+h*slope)
for step in [R(1),R('.37')]:
    tones=[R('.36'),R('1.4'),R('5.1')]
    if step<1:tones.append(probe)
    tones=[R(0)]+tones+[-w for w in tones]
    n=fit(r,step,tones);f=fit(r+dpost,step,tones)
    ans=contrast(dpost,probe,lambda w,y:n(w) if (y-r).contains(0) else f(w))
    show('filter length %d and contrast'%len(tones),step,ans)
    assert abs(ans-(R(0) if step==1 else k*dpost))<R('1e-45')
