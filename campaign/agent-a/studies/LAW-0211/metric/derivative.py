from stress import *
L=max((fits[q]-A(1)/4-A('.01')/waves[q][1])/q**2 for q in fits)
U=min((fits[q]-A(1)/4+A('.01')/waves[q][1])/q**2 for q in fits)
pr('derivative common interval',L,U)
for h in [2,4,6,8,10,12]:
    # same tail formula as main test with twice the first neglected bound.
    # use additional terms for the larger wave numbers.
    z=F(h,2);m=44
    xi=F(1,4)-F(h*h,4096)
    total=F(0)
    for j in range(2,m):
        total+=(-1)**j*z**(2*j)*(-F(2*j*j,2*j+1)-3*j+16*j*xi)*moment(rho,j-1)/factorial(2*j)
    eps=F(32*m*sum(map(abs,rho))*z**(2*m),factorial(2*m))
    assert eps<F(1,10**38)
    result=arb(total/(a*a*I))+A(-1).union(1)*arb(eps/(a*a*I))
    if h in waves:assert result.overlaps(waves[h][0]+arb(xi)*waves[h][1])
    pr('derivative qR '+str(h),arb(xi),result)
    assert abs(result)<A('.01') or abs(result)>A('.01')
