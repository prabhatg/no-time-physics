from solve import *
l=A(4);u=A(10)
for _ in range(32):
    w=(l+u)/2
    g,x=solve_g(w)
    if x<0:l=w
    elif x>0:u=w
    else:break
a,zl=solve_g(l)
b,zu=solve_g(u)
assert zl<0<zu
pr("w lower, g, z-Z",l,a,zl)
pr("w upper, g, z-Z",u,b,zu)
L=profile(l,b.upper())
H=profile(u,a.lower())
floor=dual(l,a.mid())
roof=values(H)[2]
assert floor<roof and roof-floor<A('1e-6')
pr('primal dual and causal bounds',floor,roof,kc(floor),kc(roof))
for r,m,n in zip(rows0,L,H):pr("threshold, lower, upper",r[0],m,n)
