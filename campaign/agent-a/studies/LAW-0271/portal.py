"""Shape test for the aligned doublet variant with a common mass scale."""
from flint import arb as A,ctx
ctx.prec=170
def row(tag,*a):print(tag,*(x.str(11) for x in a))
m=A(1100);N=A('9059.320649');T=A('.02549897756')**2
t=A(246)**2/2
target=A('.0989117643118')
B=16*A.pi()**2
gap=((N-m)**2+4*T*t).sqrt()/2-(N-m)/2
def shape(N,T):return 2*T*(m*m+N*N+m*N)/B
k=shape(N,T)
row('T gap_GeV mixed_log_coefficient half_contrast ratio',T,gap,k,k*A(2).log()/2,k*A(2).log()/2/target)
assert gap>A('.00247')
for d in ['.0002','.001991465']:
    D=A(d);y2=D*(N-m+D)/t
    K=shape(N,y2)
    # Complex Yukawas: heavy block at ±N, light eigenvalues within .01 GeV of m
    lowT=D*(N-m-A('.01'))/(2*t)
    low=2*lowT*(m*m+N*N-m*N)/B
    row('gap y_aligned B_aligned contrast min_complex_B min_complex_contrast',D,y2.sqrt(),K,K*A(2).log()/2,low,low*A(2).log()/2)
    assert low*A(2).log()/2>target
# Equal real Yukawas. Maximum mass for the illustrative curvature budget.
def stress(X):
    d=A('.0002')
    return shape(X,d*(X-m+d)/t)*A(2).log()/2
lo=110000;hi=906000
while hi-lo>1:
    mid=(lo+hi)//2
    if stress(A(mid)/100)<target:lo=mid
    else:hi=mid
l=A(lo)/100;h=A(hi)/100
assert stress(l)<target and stress(h)>target
row('mass_cap_bracket_and_half_contrasts',l,h,stress(l),stress(h))
