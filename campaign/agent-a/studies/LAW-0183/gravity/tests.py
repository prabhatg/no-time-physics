import z3 as z
A,B,D,H,X,R,Y,P,Q,K,V,W=z.Reals("A B D H X R Y P Q K V W")
def ask(name,*conditions,sat=False):
    s=z.Solver()
    s.add(*conditions)
    result=s.check()
    if result==z.sat:
        m=s.model()
        assert all(z.is_true(m.eval(c,model_completion=True)) for c in conditions)
    print(name,result)
    assert result==(z.sat if sat else z.unsat)
base=[H>0,B>0,D>0,K>0,A>0]
ask('negative bulk off defect',B<0,X==0,B+D*X>=0)
ask('no normal equality',*base,B*H==B*H+D)
ask('isotropic matter still split',*base,(B*H+D)/(B*H+D)==B*H/(B*H+D))
ask('joint necessary',*base,B*H*(K*H+A)==K*H*(B*H+D),B*A!=K*D)
ask('joint sufficient',*base,B*A==K*D,B*H*(K*H+A)!=K*H*(B*H+D))
ask('gravity unit rival',H==8,B==1,6*D<1,20*D>1,10000*B*H>9801*(B*H+D),sat=True)
ask('normal failure',B==D,D>0,H==32,10000*B*H>=9801*(B*H+D))
ask('pressure drops tension',B*(H+X)+D-(B*H+D)!=B*X)
ask('vacuum offset survives',B>0,D<0,B+D==0,sat=True)
ask('q kernel',*base,Q>0,X*(2*B*Q+D*Q*Q)==1,X<=0)
S=[R>0,R<1,0<X,X<1]
ask('Bloch root positive',*S,(1-X)*(1-(1-2*R)**2*X)<=0)
ask('pair attractive',*S,R**2*X/(1-R**2*X)<=0)
ask('physical branch sign',*S,0<Y,Y<1,R**2+(1-2*R)*Y<=0)
ask('effective light cone',*base,V>0,V<=1,(B*H+D)*V**2>B*H*V**2+D)
# A fixed face eigenvalue e>0 obeys pointwise tangent bounds. Many-body variance is >=0.
ask('concavity after marginalization',P>=0,Q>=0,P+Q>0,-P-Q>=0)
ask('face tangent order',A>0,B>A,X>=0,1/(A+X)<=1/(B+X))
ask('six face conversion',P<0,Q<0,P<=Q,X>=P,X<=Q,6*X>=0)
ask('common shift cancellation',(A+X)-(B+X)!=A-B)
ask('pointwise conversion contrast',A>B,B>1,X>=-1,X<=1,(B-X)*(A+1)>(B+1)*(A-X))
