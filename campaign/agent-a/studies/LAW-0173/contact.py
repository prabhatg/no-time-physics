from flint import arb as A,ctx
ctx.prec=180
h=1/(2*A.pi()*A(6).sqrt())
x=1/(3*h)
print("slopes, fitted xi, Q=1 visibility, condensate force")
for v in [-3*h,-6*A.pi()*h,-x,A(2).root(4)**-1,2*x/(1+6*x)]:print(v.str(14))
