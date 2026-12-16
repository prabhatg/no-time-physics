from critical import *
def exponent(g,Li):
    y,w,D,x,L,load=g
    u,v=y
    K=[a*a*(3+2*D/a)/b+3*c*a**4 for a,b in zip(y,w)]+[3*c*u*u*v*v]
    G=[a*a*b*(3-(4*x-2*D/b)/(3*a))+c*a**4*(4*b-1) for a,b in zip(y,w)]+[c*u*u*v*v*(2*sum(w)-1)]
    def det(m):return m[0]*m[1]-m[2]**2
    assert pd(K)
    s=K[0]*G[1]+K[1]*G[0]-2*K[2]*G[2]
    h=s*s-4*det(K)*det(G)
    assert h>0
    lam=2*det(G)/(s+h.sqrt())
    ratio=117*(load/Li).sqrt().sqrt()/(x/3).sqrt()
    return lam,ratio*(-lam).nonnegative_part().sqrt()
u,v=4.675,6.75
Li=geometry(A(v),l0)[-1]
print('upper endpoint load, lambda_min, Gamma/H',float(Li),*[float(t) for t in exponent(geometry(A(v),l0),Li)])
for n in [1024,4096]:
    nodes=[A(u)+(A(v)-A(u))*j/n for j in range(n+1)]
    loads=[geometry(x,l0)[-1] for x in nodes]
    total=A(0)
    for j in range(n):
        g=geometry(nodes[j].union(nodes[j+1]),l0)
        assert g and loads[j+1]>loads[j]
        lam,gamma=exponent(g,Li)
        total+=gamma*(loads[j+1]/loads[j]).log()/4
    print('boxes, principal exponent and exp',n,round(float(total.lower()),5),round(float(total.upper()),5),total.exp())
    if n==4096:
        assert total>A('1.11') and total<A('1.14') and total.exp()<A('3.14')
