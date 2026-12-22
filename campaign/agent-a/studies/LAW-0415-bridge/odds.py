"""Upper Riemann sum for a decreasing envelope. All stated inequalities use Arb."""
from flint import arb as A,ctx
ctx.prec=140
sig=(A('1.1')**2+A('.2')**2).sqrt()/10**13
def floor(q0,R,k,w,steps):
    q=A(q0)*A(R)
    q=q/(1+q)
    x=A(0)
    y=A('1e-13')
    val=A(0)
    while True:
        last=y>1
        if last:y=A(1)
        u=(q*x).atan()/sig
        h=1+(w*u)**2
        val+=(y-x)*(-(k*u)**2/(2*h)).exp()/h.sqrt()
        if last:break
        x=y
        y=y*(1+A(1)/steps)
    return 5*A.pi()/(32*val)
for m,a,b in [('.00148','.00014','.00031'),('.005','.0004','.0008')]:
    w=(A(a)**2+A(b)**2).sqrt()
    for q0 in ['.00000922','.00108']:
        for R in ['1','.01','.0001']:
            low=floor(q0,R,A(m),w,64)
            fine=floor(q0,R,A(m),w,256)
            assert abs(fine/low-1)<A('.01')
            if R=='1':
                assert fine>(44000 if m=='.00148' else 150000)
            print(m,q0,R,'BF greater than',int(float(fine.lower())*.9999))
            assert fine>A(int(float(fine.lower())*.9999))
