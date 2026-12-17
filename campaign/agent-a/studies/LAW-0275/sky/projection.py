from flint import ctx,arb as R
ctx.prec=200
tot=R(0)
for j,row in enumerate(open('pairs.dat').read().splitlines()[2:]):
    z,m,dm,h,dh,r=map(R,row.split())
    A=2*(1+z)*((1+z).sqrt()-1)
    err=(dm**2+(A*dh)**2-2*A*r*dm*dh).sqrt()
    residual=(A*h-m)/err
    assert residual>0 or residual<0
    if residual>0:tot+=residual**2
    print('z, lower DM/DH, deficit/error, cumulative chi-square lower',*(x.str(10) for x in (z,A,residual,tot)))
    if j==4:train=tot
print('training >25',train>25,'reserved >3 sigma',residual>3)
for name,x in [('train',train),('all',tot)]:
    print(name,'likelihood cap',(-x/2).exp().str(10))
