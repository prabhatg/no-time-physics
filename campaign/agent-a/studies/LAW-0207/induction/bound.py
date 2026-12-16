from flint import arb as A, acb as C, ctx
ctx.prec=162
rows=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
B=8*A(2).log()/3
Z=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in rows)
target=16*Z/17
families={'empty':[],'eight':[(8,3,1)],'one':[(1,3,1),(3,2,2),(3,1,4)],'three':[(3,3,1),(9,2,2),(9,1,4)]}
Qs=[A(1)/4,A(1),A(4),A(16)]
def tree(Q,mu):
    return 1/(Q+mu*mu)+1/(16*(Q+1))
def old(Q,g):
    ret=0
    for a,s,d in rows:
        c=A(10) if s else A(40)/3
        # t solves g(t-a)(t+Q)=ct
        j=A(a)-Q+c/g
        U=(j+(j*j+4*a*Q).sqrt())/2
        ymax=(1-a/U).sqrt()
        def fn(y,analytic):
            u=1-y*y
            if not u.real>0:return C('nan')
            t=a/u
            m=(s*y**3+d*y*(5-2*y*y))/30
            return 2*a*y/(u*u)*m*(c/(t+Q)-g*y*y)
        z=C.integral(fn,0,ymax,abs_tol=1e-22,rel_tol=1e-22)
        assert z.imag.contains(0) and z.real>0
        ret+=z.real
    return ret
def light(Q,g,r):
    h=4*r/g
    if h<=Q:
        return 16*r*r.sqrt()/(3*(g*Q).sqrt())
    assert h>Q
    return 2*r*(h/Q).log()-g*(h-Q)/6+8*r/3

def upper(v):
    return str(int((v*10**9).upper().ceil().unique_fmpz()))
def run():
    print('spectrum,4Q,4g,old_plus_budget,extra,hard_cap,soft_fraction_mu_half,soft_fraction_mu_quarter')
    best={}
    for q,Q in zip([1,4,16,64],Qs):
        for gi in [1,2,4,8,16,32,64]:
            g=A(gi)/4
            z=old(Q,g)+g*B
            for name,fam in families.items():
                extra=sum([n*light(Q,g,A(l*l)/9) for n,l,_ in fam],A(0))
                cap=z+extra
                soft=[(cap+Z/(101*Q*tree(Q,m)))/target for m in [A(1)/2,A(1)/4]]
                print(name,q,gi,*map(upper,[z,extra,cap,*soft]),sep=',')
                for j,t in enumerate(soft):
                    key=name,q,j
                    if key not in best or t<best[key]:best[key]=t
    assert all(t<A('.99') for t in best.values())
if __name__=='__main__':
    run()
