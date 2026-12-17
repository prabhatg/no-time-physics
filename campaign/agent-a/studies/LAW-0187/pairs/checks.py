import z3 as z
def verify(name,goal,*given):
    S=z.SolverFor('QF_NRA')
    S.add(*given,z.Not(goal))
    r=S.check()
    print(name,r)
    assert r==z.unsat
x,y,u,v,W,H,C,L=z.Reals('x y u v W H C L')
# At a fixed lag multiply out positive common denominators.
verify('periodic-decomposition',(x+y)*(u+v)==x*u+y*v+x*v+y*u)
verify('energy-difference-below-sum',(x-y)**2<(x+y)**2,x>0,y>0)
verify('positive-mixture-bound',W*C+H*x>=L*(W+H),W>=0,H>=0,C>=L,x>=L)
verify('thermal-false-binding',W*L+H*x<L*(W+H),W>=0,H>0,x<L)
verify('inversion-monotone-factor',1-x*u>1-y*u,x<y,u>0)
# Permuting the four species leaves their total quadratic coefficient isotropic.
verify('trace-blind',144*x+100*y+100*u+100*v+100*x+144*y+100*u+100*v+
       100*x+100*y+144*u+100*v+100*x+100*y+100*u+144*v==444*(x+y+u+v))
# A finite periodic lattice cannot source a net unit charge.
for L in [4,6,8]:
    # First sum Gauss law over each yz plane, leaving net x flux F.
    F=[z.Real('F%d'%i) for i in range(L)]
    S=z.Solver()
    S.add(*[F[i]-F[i-1]==int(i==0) for i in range(L)])
    print('unit charge Gauss law',L,S.check())
    assert S.check()==z.unsat
    # C-conjugation flips through the seam and changes the boundary problem.
    S=z.Solver()
    S.add(F[0]+F[-1]==1,*[F[i]==F[i-1] for i in range(1,L)])
    print('sign seam real flux',L,S.check())
    assert S.check()==z.sat
    # If all links have integral electric flux and the unmodified constraint is
    # imposed at every site, the total on the sign seam is even.
    F=[z.Int('N%d'%i) for i in range(L)]
    for n in [1,2]:
        S=z.Solver()
        S.add(F[0]+F[-1]==n,*[F[i]==F[i-1] for i in range(1,L)])
        print('sign seam integer flux',L,'source',n,S.check())
        assert S.check()==(z.unsat if n==1 else z.sat)
