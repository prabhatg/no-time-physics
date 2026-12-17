from flint import arb as A,ctx
ctx.prec=192
def show(label,*xs):print(label,*[A(x).str(11) for x in xs])
for gd,m in [('116.540329','.00372875'),('124.524926','.003771204')]:
    gd=A(gd)
    m=A(m)
    r=A('10.75')/gd
    N=4*r.root(3)**4/7
    om=m*A('2891.2')/A('10536.7')*A('.2776566')/gd
    T=A('.000234865')*(A('3.90909')/gd).root(3)
    show('g N SO S4 omega nuGHz p0 p/m',gd,N,N/A('.07'),N/A('.03'),om,m/A('4.135667696e-6'),A('2.70118')*T,A('2.70118')*T/m)
    assert N<A('.024') and om<A('.0000025')
f=A('.59674').union(A('.60133'))
g=A('106.75').union(A('207.25'))
k=A('9059.32064871')/2
F=1-f
n=43*(A('10.75')/g).root(3)*f/(7*F)
T=A('1555848.307')*(15*F/(A.pi()**2*g)).root(4)
p=k/T*A('.000234865')*(A('3.90909')/g).root(3)
z=A('.00372875')/p-1
om=A('.00372875')*A('2891.2')/A('10536.7')*3*T*f/(4*k*F)
for name,x in zip(("free_N","free_T","free_z","free_omega"),(n,T,z,om)):show(name+"_bounds",x.lower(),x.upper())
assert n>3 and z>2000 and om>A('.08')
for g0 in ['9.63','5.74','21.10']:
    ratio=A(g0)/A('5.74')
    show('g_13 cold_power_scale solar_event_scale',g0,ratio**2,ratio**4)
