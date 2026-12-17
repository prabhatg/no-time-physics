from flint import arb as A,ctx
ctx.prec=165
def show(tag,*args):
    print(tag,*[x.str(11) if isinstance(x,A) else x for x in args])
m=A(1100);v=A(246);B=16*A.pi()**2
f=(A('2.435e18')*A('.938272')).sqrt()
def split(inv):
    x=A('91.19')/m
    j=(1-x**2/4).sqrt()
    z=-x*x+x**4*x.log()+4*x*(1+x*x/2)*j*(2*j/x).atan()
    return m*z/(4*A.pi()*inv)
rad=split(59*A(5)/3+A('29.57'))
show('f unit_gap radiative_MeV inv137_control',f,v*v/(2*f),1000*rad,1000*split(A(137)))
def vx(name,d):
    for n,s in [(136,800),(136,900),(184,800),(56,1650)]:
        target=A('.9315')*n
        mu=target*(m-d)/(target+m-d)
        gap=mu*(s/A('299792.458'))**2/2
        if name=='unit':show('isotope_speed_gapkeV_scaleGeV',n,s,gap*10**6,v*v/(2*gap))
        if name in ('unit','10TeV','low','aligned'):assert (gap<d)==(name!='unit')
def emit(tag,N,y,mode):
    u2=y*y*v*v/2
    if mode=='one':
        # positive root of delta * [(N+delta) - m²/(N+delta)] = u²
        def eq(x):return x*((N+x)-m*m/(N+x))-u2
        lo=A(0);hi=A('.01')
        for _ in range(100):
            j=(lo+hi)/2
            if eq(j)>0:hi=j
            else:lo=j
        assert eq(lo)<0 and eq(hi)>0
        D=lo.union(hi)
        l=((D*D+4*m*m*N/(N+D)).sqrt()-D)/2
        assert l<m and l>1099
        delta=m-l
        # vector (1,m/l,-u/(N-l)) on the positive eigenvalue
        z=(1-(m/l)**2)/(1+(m/l)**2+u2/(N-l)**2)
    else:
        sign=1 if mode=='sym' else -1
        t=N-sign*m
        D=((t*t+4*u2).sqrt()-t)/2
        delta=D if mode=='sym' else A(0)
        z=A(0)
    show(tag+'_y_gapMeV_chargedMeV_axialZ',y,1000*D,1000*(delta+rad),z)
    vx(tag,D)
    return D
vx('unit',v*v/(2*f))
y=A('.02549897756')
emit('10TeV',A(10000),y,'one')
emit('low',A('1368.44355'),A('.005645369'),'one')
N=A('9059.320649')
for label,z in [('aligned',y),('half',y/2),('quarter',y/4)]:emit(label,N,z,'sym')
emit('opposite',N,y,'antisym')
show('N_unpaired_N4over2B',N**4/(2*B))
# Aligned y: only the (m,N) submatrix mixes; absolute change of fourth
# trace is 4u²(m²+N²+mN)+2u⁴. Only m,N proportional to Φ are varied.
U=y*y*v*v/2
show('order_dependent_mixed_fourth_aligned',4*U*(m*m+N*N+m*N)/(2*B))
