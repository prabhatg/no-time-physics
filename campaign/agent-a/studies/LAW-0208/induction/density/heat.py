from flint import arb as A,ctx
ctx.prec=140
Y=A(1)/16
for n,upper in [(8,'1.27e-5'),(7,'2.55e-13')]:
 for l in (1,4,16):
    b=4*Y/(l*l)
    v=n*4*Y*Y*((1/b.sqrt()).atan()/b.sqrt()-1/(1+b))
    lo=v-n*4*Y*A(upper)**2
    assert lo>0
    print(n,l,'rate',lo.union(v).str(12),'asymptotic slope',(n*A.pi()*Y*Y.sqrt()).str(12))
