import z3 as z
def ask(name,ans,*expr):
 s=z.SolverFor('QF_NRA')
 s.add(*expr)
 assert s.check()==ans
 print(name,ans)
 if ans==z.sat:print(s.model())
x,y,a,b,r,m,c=z.Reals('x y a b r m c')
N=z.unsat;P=z.sat
ask('monotone',N,x>=0,x<=y,y<=.8,x**3*(1-x**4)>y**3*(1-y**4))
ask('turn',P,x>=0,x<y,y<=1,x**3*(1-x**4)>y**3*(1-y**4))
ask('bound',N,x>=-m,x<=m,m>=0,(3*x*x-7*x**6)**2>(3*m*m+7*m**6)**2)
ask('extension',N,a>=.22038,b>=.01716,a+46*b<=1)
ask('kernel',N,r>=0,y>=0,y<=m,r*y<=b,r*y**3>b*m*m)
ask('escape',P,x==.03,y==.0002,x**3*(1-x**4)/4+a<0)
ask('cap',N,x>=1,0<=c,c<=1,x*x*c*c>=x*x-1,(1-c)*x*x>1)
F,M,U,G=z.Reals('F M U G')
gate=[G>=0,2*G+5*U==6*M,F>=0,F<=1,(16*M-1)**2<=F*(256*U-32*M+1)]
ask('w_nonnegative',N,*gate,4*U>=3,F*173<81)
ask('radiation',N,*gate,U==1,F*2073<1369)
ask('radiation_moment_relaxation',P,*gate,U==1,F*2073==1369)
