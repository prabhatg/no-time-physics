import z3 as z
def query(name,ans,*rules):
    s=z.SolverFor('QF_NRA');s.add(*rules)
    assert s.check()==ans
    print(name,ans)
    if ans==z.sat:
        print('model',sorted((str(i),str(s.model()[i])) for i in s.model().decls()))
a,b,c,d,g,r,v,w,k,t,l,h,p=z.Reals('a b c d g r v w k t l h p')
query('one',z.unsat,c>0,c*a==b*c,a!=b)
query('two',z.sat,a==2,b==3,c==1,d*a==c*b,g*a*b**3==1)
query('conformal',z.sat,a==1,b==2,c*a**4==1,d*b**4==1,c!=d)
query('homogeneous',z.unsat,a>0,b>0,c>0,c*a**4==1,c*b**4==1,a!=b)
query('unknownEfficiency',z.sat,g==1,c==2,c*h==g,h>0,h<1)
query('calibrated',z.unsat,g==1,c==2,c*h==g,h==1)
query('independentReadout',z.sat,c==1,c*d**4==1,d>0,k==0,r>0)
query('conserved',z.unsat,r>0,r+p==0,d+3*h*(r+p)==0,d!=0)
query('matchedSources',z.sat,r>0,r+p==0,d+3*h*(r+p)==k,k!=0,d!=0)
query('dust',z.unsat,h>0,r>0,d+3*h*r==0,d>=0)
# Same worldline variance, two possible residuals.
query('independentArcs',z.sat,v==1,w==3,k==0,v**2>w*k,v<w)
query('uniformArcs',z.sat,v==1,w==3,k==v,v**2<w*k,v<w)
query('opposite',z.unsat,w>v,v>0,k>=0,k*w<v*v,k/v**2>=1/w)
query('sharedNull',z.unsat,t==0,p==t*(1+h*t),p!=0)
