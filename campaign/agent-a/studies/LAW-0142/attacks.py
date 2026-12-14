"""Deliberate omissions in the parent and flavor contractions."""
from cross import kernel,poly,m,S
for mass,kind in [(0,'P'),(1,'Q')]:
    def net(endpoint=True):
        x,u=kernel(mass,kind,0,endpoint);y,v=kernel(mass,kind,2,endpoint)
        s=sum(m.moments(poly(x[g]-y[g]),mass) for g in set(x)|set(y))
        t=sum(m.moments(poly(u[g]-v[g]),mass,g) for g in u)
        return s,t
    p,q=net()
    a,b=net(False)
    assert b==q and q!=0
    if kind=="P":assert p!=a
    print(kind,'missed derivative change',S.factor(m.Qfield.to_sympy(a-p)))
    print(kind,'missing seagull change',S.factor(m.Qfield.to_sympy(-q)))
