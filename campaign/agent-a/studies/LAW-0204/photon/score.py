from flint import arb as A, acb as B, ctx
from guard import X,S,D,C
ctx.prec=148
def tick(z):
    i=(z*10**12).floor().unique_fmpz()
    assert i is not None, z
    return int(i)

def integral(fn,upper=1):
    v=B.integral(fn,0,upper,abs_tol=1e-26,rel_tol=1e-25)
    assert v.imag.contains(0)
    return v.real

def run(L):
    h=1/A(L*L)
    T=4*L*L
    fields=[]
    for m,s,d,c in zip(X,S,D,C):
        x=A(str(m))
        j=(h*x).expint(1)
        y=x*j.exp()
        assert y>x
        fields.append((x,s,d,c,j,y))
    z0=sum((s+4*d)*j/3 for x,s,d,c,j,y in fields)
    c1=sum(c*y for x,s,d,c,j,y in fields)
    c2=sum(c*y*y for x,s,d,c,j,y in fields)
    c2log=sum(c*y*y*y.log() for x,s,d,c,j,y in fields)
    print('soft',L,*map(tick,[z0,c1,c2,c2log]),sep=',',flush=True)

    def response(Q,heat):
        def integrand(v,ana):
            w=Q*v*(1-v)
            if not (fields[0][0]+w.real>0):
                return B('nan')
            result=0
            for x,s,d,c,j,y in fields:
                z=((x+w)*h).expint(1) if heat else (y+w).log()-(x+w).log()
                result+=(s*(1-2*v)**2+8*d*v*(1-v))*z
            return result
        value=2*integral(integrand,A(1)/2)
        assert value>0
        return value

    def bound(Q):
        def part(x,s,d):
            def integrand(b,ana):
                u=1-b*b
                if not u.real>0:
                    return B('nan')
                rho=(s*b**3+2*d*b*(3-b*b))/3
                return 2*b/u*rho*Q*(T*u-4*x)/(T+Q)/(4*x+Q*u)
            return integral(integrand,(1-4*x/T).sqrt())
        return sum(part(x,s,d) for x,s,d,c,j,y in fields)

    for k in [4,2,1]:
        Q=1/A(k*k)
        zh,zm=(response(Q,heat) for heat in [True,False])
        lo=T/(T+Q)*z0-bound(Q)
        print('probe',L,k,*map(tick,[zh,zm,lo,lo-zh,zm-lo,(lo-zh)/z0,(zm-zh)/z0]),sep=',',flush=True)
    for flag in [True,False]:
        f=[response(r*L*L,flag)*r for r in (32,64,96)]
        diff=f[0]+f[2]-2*f[1]
        print('heat' if flag else 'mass',L,*map(tick,[*f,diff]),sep=',',flush=True)

print('# lower endpoints in units 1e-12 after integer labels')
print('# soft,L,z(0),heavy_c1,heavy_c2,heavy_c2log')
print('# probe,L,1/k,heat,mass,lower_bound,excess_heat,slack_mass,excess_heat/z0,split/z0')
print('# heat or mass,L,F32,F64,F96,second_difference')
for cutoff in (4,8,16,64,128):
    run(cutoff)
