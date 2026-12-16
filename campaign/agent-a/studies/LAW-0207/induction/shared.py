from bound import A,B,Z,target,tree,families,Qs,rows,ctx
ctx.prec=270
def evaluate(fam,m,Q=None):
    z=cost=J=E=mag=A(0)
    for n,q,l in fam:
        r=A(q*q)/9
        x=(l*m)**2
        a=4*x
        assert a<A(1)/4
        b=(1-a).sqrt()
        if Q is None:
            z+=4*n*r*(b.atanh()-b)
        else:
            t=(1+a/Q).sqrt()
            z+=4*n*r*(b.atanh()-t*(b/t).atanh())
        cost+=n*(b**3-3*a*(b.atanh()-b))/6
        J+=2*r*n*(1-4*a).sqrt()
        E+=6*n*x.expint(2)/(48*A.pi())
        mag+=n*r
    return z,cost,A.pi()*J/Z,E,75+mag

def root(fam):
    l,h=A('1e-20'),A('.01')
    assert evaluate(fam,l)[0]>target>evaluate(fam,h)[0]
    for _ in range(120):
        m=(l+h)/2
        value=evaluate(fam,m)[0]
        if value>target:l=m
        else:assert value<target;h=m
    m=l.union(h)
    assert evaluate(fam,l)[0]>target>evaluate(fam,h)[0] and m.rad()/m<A('1e-20')
    return m
def pr(name,*vals):
    for v in vals:
        assert v.rad()<A('1e-12')
    print(name,*[v.str(13) for v in vals])
pr('Z target B',Z,target,B)
heat0=sum((s+d)*(A(a)/4).expint(2) for a,s,d in rows)/(24*A.pi())
net0=sum(v*(A(a)/4).expint(2) for (a,s,d),v in zip(rows,[-28,64,-47,11,0]))/(24*A.pi())
pr('tower_E,C,net',heat0,net0-heat0,net0)
for name in ['eight','one']:
    f=families[name]
    m=root(f)
    z,cost,width,E,mag=evaluate(f,m)
    assert 0<cost<B and width>A('.01') and z.overlaps(target)
    pr(name+' m,z,spent,bare_fraction,light_width_over_mass,added_E,added_C,unfiltered_mag',m,z,cost,1-cost/B,width,E,-E,mag)
    for Q in Qs:
        zq=evaluate(f,m,Q)[0]
        assert target>zq>0
        rat=[]
        for mu in [A(1)/2,A(1)/4]:
            h=Q*tree(Q,mu)*(target-zq)/Z
            assert 1>h>1/A(101)
            rat.append(1/(1-h))
        pr(name+' Q,zq,dressed_over_tree_mu_half,quarter',Q,zq,*rat)
