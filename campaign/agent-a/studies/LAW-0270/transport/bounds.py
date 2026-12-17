from flint import arb as A,ctx
from pathlib import Path
ctx.prec=145
for name in ['base640','fine640','base1600','fine1600']:
    p=Path('../waves/'+name+'.dat')
    assert p.exists()
    bins=[]
    for row in p.read_text().splitlines():
        if row.startswith('#'):continue
        k,u,r,_=map(A,row.split())
        assert k>=0 and u>=0 and r>=0
        # Entire zero cell is omitted for this lower bound
        bins.append((k,u,r))
    s=sum(u+r for k,u,r in bins)
    # Use a stepwise constant lower estimate of all factors via x=k² Jensen
    # average in nonzero radial rest-mass measure. Restrict support, no UV assumption.
    J=sum(r/(1+k*k).sqrt() for k,u,r in bins if k>0)/s
    K=sum(k*k*r/(1+k*k).sqrt() for k,u,r in bins if k>0)/s/J
    # (1+x/a²)^−1/2 is convex on x>=0.
    print('spectrum J K',name,J.str(9),K.str(9))
    def bound(factor):
        g=A('.0091')*factor
        d=A(1)/16
        h=0
        for j in range(83*16):
            a=1+d*j;b=a+d
            h+=d*(-g*(b*b-1)/2).exp()/(1+K/(a*a)).sqrt()
        return (1+J*h).log()/4
    for i in [1,2,5,10,20]:
        y=bound(i)
        print(i,y.str(9),y>A('.1874414'))
    assert bound(1)>A('.1874414')
