"""Arb tube proof for the two-loop S=1.1 TeV benchmark."""
from flint import arb as A,ctx
ctx.prec=145
pi=A.pi()
def row(s):return list(map(A,s.split()))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def rhs(sup,L,Q,DU):
    if sup:
        b=row('6.6 1 -3')
        B=[row('7.96 5.4 17.6'),row('1.8 25 24'),row('2.2 9 14')]
        c=row('5.2 6 4');d=[A(13)/15,A(3),A(16)/3]; y3=A(6)
    else:
        b=[A('4.1'),-A(19)/6,A(-7)]
        B=[row('3.98 2.7 8.8'),row('.9 35/6 12'),row('1.1 4.5 -26')]
        c=row('1.7 1.5 2');d=row('.85 2.25 8');y3=A('4.5')
    for dim,w,h,n in [(1,2,-3,L),(3,2,1,2*Q),(3,1,4,2*DU),(3,1,-2,DU)]:
        if not n:continue
        assert sup
        C=[A(h*h)/60,A(w*w-1)/4,A(4)/3 if dim==3 else A(0)]
        for i in range(3):
            T=n*dim*w*C[i]/[1,3,8][i]
            b[i]+=2*T
            for j in range(3):
                B[i][j]+=T*(8*C[j]+(4*[0,2,3][i] if i==j else 0))
    b=[-u/(2*pi) for u in b]
    B=[[u/(8*pi*pi) for u in r] for r in B]
    c=[u/(32*pi**3) for u in c]
    d=[u/(2*pi) for u in d]; y3/=8*pi*pi
    def deriv(x):
        a=[1/u for u in x[:3]];z=x[3]
        return [b[i]-dot(B[i],a)+c[i]/z for i in range(3)]+[z*dot(d,a)-y3]
    return deriv
for step in [200,400]:
    x=[A('59 +/- .05'),A('29.57 +/- .05'),A('8.47 +/- .10'),A(1)]
    lo=A('91.19')
    for hi in [1100,30000,100000,10**9,2*10**9]:
        f=rhs(lo>=1100,lo>=1100,lo>=30000,lo>=100000)
        dt=(A(hi)/lo).log()
        N=int(float(dt)*step)+1
        dt/=N
        for j in range(N):
            rad=[A('.03')]*3+[A('.03')*(1+x[3].upper())]
            box=[u+A(0,r) for u,r in zip(x,rad)]
            assert min(box)>0 and box[0]>box[1]
            if hi<=10**9:assert min(box[:3])>5
            dx=[dt*v for v in f(box)]
            assert all(abs(v)<r for v,r in zip(dx,rad))
            x=[u+v for u,v in zip(x,dx)]
        print(step,hi,*[a.lower().str(7)+'..'+a.upper().str(7) for a in x])
        lo=A(hi)
    assert x[2]<5
