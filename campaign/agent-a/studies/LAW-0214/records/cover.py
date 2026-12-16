from flint import arb as A,ctx
ctx.prec=220
n=2**21; mu=A.pi()/24*n
ep=A(1)/25; ratio=(1+ep)/(1-ep)
c=ratio.sqrt().sqrt()
r=1/c
print('clock scale factors',r.str(8),c.str(8))
# Bound each marginal upper and lower tail by Chernoff at 4%.
means=[mu,mu/4,mu/4*(A(4)/5)**4,mu,mu*(A(6)/5)**4]
for shared in [False,True]:
 for l in [A(7)/10,A(14)/25]:
    v,w=(A(6)/5)**2-l*l,1-l*l
    if shared: means.extend([mu*v*v,mu*w*w])
    if shared:
        r=(1-ep).sqrt().sqrt();c=(1+ep).sqrt().sqrt()
    k=A(11)/10
    dlo=(v*r*r-w*c*c)/(4*k*c)
    dhi=(v*c*c-w*r*r)/(4*k*r)
    assert 0<dlo<dhi
    lo=((k*r)**2+dlo*dlo-(v+w)*c*c/2).sqrt()
    hi=((k*c)**2+dhi*dhi-(v+w)*r*r/2).sqrt()
    if shared:lo/=c;hi/=r
    print('shared',shared,'arm,offset extrema, arm extrema, arm scale factors',*[x.str(9) for x in (l,dlo,dhi,lo,hi,lo/l,hi/l)])
    if shared:assert A(9)/10<lo/l<hi/l<A(11)/10
bound=sum(2*(-x*ep**2/(2+ep)).exp() for x in means)
print('minimum expected count, count of marginals, family failure upper bound',min(means).str(10),len(means),bound.str(10))
assert bound<A(1)/100 and A(9)/10<r<c<A(11)/10
