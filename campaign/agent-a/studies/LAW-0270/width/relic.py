from freezeout import solve
# Only a kinetic benchmark. Same initial temperature for populated doublet and visible bath.
for q in [.8,1.,1.2]:
    a=solve(1100,q)
    b=solve(1100,q,fine=True)
    assert abs(a[0]-b[0])<1.e-6 and b[3]>1.e5
    print('factor Omega xF T_F GammaToH_x5',q,*['%.7g'%x for x in [b[0],b[1],1100/b[1],b[3]]])
