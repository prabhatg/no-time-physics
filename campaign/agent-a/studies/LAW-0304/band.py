from spectrum import A,C,P,pi,tail,c,U,q,val,detail
def X(y):
    return val(C(y),1,1)[0].real+A(0,tail.upper())
def H(y,r):
    y=A(y); x=X(y); R=r*r
    return y*(x+c*R*(1+U*x/R).log())
x0=X(A(1)/4); x1=X(A(1))
lo=x0/4*(1+2*c*U/(2+U*x0))
hi=x1*(1+c*U)
print('uniform lower at .25, upper at 1, lower at 1, half gap')
detail(lo,hi,x1*(1+c*U/(1+U*x1)),(lo-hi)/2)
assert lo>A('1.129') and hi<A('1.087') and x1*(1+c*U/(1+U*x1))>1
# H>=1 from zero up to certified root: X=1/y+B+C log y
# B,C are series without the pole.
def poly(y):
    b=d=b1=d1=A(0)
    for u,v in reversed(P[1]):
        b1=b1*y+b;d1=d1*y+d
        b=b*y+u;d=d*y+v
    e=A(0,tail.upper())
    return b+e,d+e,b1+e,d1+e
b,d,_,_=poly(A('.005','.005'))
assert d<0 and b+d*A('.01').log()>0
def bounds(y,r):
    b,d,j,k=poly(y)
    f=b+d*y.log()
    # x=y X, and x'=d(yX)/dy
    x=1+y*f
    dx=f+d+y*(j+k*y.log())
    R=r*r
    u=U*x/(R*y)
    L=c*R*(1+u).log()
    return x+y*L-1,dx+L+c*U*(dx-x/y)/(1+u)
for r in [2,4,8,16]:
    a=A('1.5');b=A('1.6')
    for _ in range(38):
        m=(a+b)/2
        if H(m,r)>1:a=m
        else:assert H(m,r)<1;b=m
    def check(l,h,neg):
        x=(l+h)/2+A(0,(h-l)/2)
        v,d=bounds(x,r)
        if (d<0 if neg else v>0):return 1
        assert h-l>A('1e-10')
        return check(l,(l+h)/2,neg)+check((l+h)/2,h,neg)
    print('r, subdivisions, H(.25),H(1), root and sqrt')
    print(r,check(A('.01'),A('1.5'),False),check(A('1.5'),A('1.6'),True))
    detail(H('.25',r),H(1,r),a,b,a.sqrt(),b.sqrt())
# Slit disk bound for the regular remainder. On |w|=1 the pole has mean zero.
B=1+sum((u*u+pi*pi*v*v).sqrt() for u,v in P[1])+tail
mean=P[1][0][0]+sum((-1)**j*v/j for j,(u,v) in enumerate(P[1]) if j)+A(0,tail.upper())
R=A('1.69')**2
assert R>U*B
err=c*(U*B)**2/(2*(R-U*B))
M=(1+c*U)*B+err
top=(1+c*U)*mean+err
print('circle X, mean X, log error, circle f, mean f upper, remainder upper')
detail(B,mean,err,M,top,top+M/99)
assert top+M/99<A('-.02')
# Loewner matrix for H: gram of sqrt(s)/(y+s)
for r in [2,4,8,16]:
    for i in range(5,0,-1):
        x=A(1)/2**i;y=2*x
        D=bounds(x,r)[1]*bounds(y,r)[1]-((H(y,r)-H(x,r))/(y-x))**2
        print('Loewner',r,i,D.str(9))
