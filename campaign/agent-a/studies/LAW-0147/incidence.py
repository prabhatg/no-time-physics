def special(n,W,X,V,chart,form):
    import sympy as s
    assert n in (26,37)
    if n==26:zero=[13,15];cols=[1,3,5];r=9
    else:zero=[19,21];cols=[7,9,11];r=3
    cols=[X[i] for i in cols];r=X[r]
    eq=[s.expand(W.diff(v).xreplace(chart(n))) for v in V]
    lin=[X[i] for i in zero]
    assert all(any(g and s.cancel(g/u).is_number for g in eq) for u in lin)
    eq=[g.xreplace(dict.fromkeys(lin,0)) for g in eq];eq=[g for g in eq if g]
    rel,=[g for g in eq if not set(cols)&g.free_symbols]
    assert rel.diff(r).is_number and rel.diff(r)
    eq=[s.expand(g.subs(r,s.solve(rel,r)[0])) for g in eq if g!=rel]
    A,b=s.linear_eq_to_matrix(eq,cols);assert b.is_zero_matrix and A.shape==(3,3)
    det=s.expand(A.det())
    B=sorted(det.free_symbols,key=str);assert len(B)==4
    # Geometric irreducibility by a low-degree discriminant or smooth evaluation
    u=next(v for v in B if s.degree(det,v)==2)
    assert s.Poly(det,u).primitive()[0].is_number
    h=s.discriminant(det,u)
    assert any(i%2 for _,i in s.factor_list(h)[1])
    from itertools import combinations
    for k in [1,2]:
        m=[A.extract(i,j).det() for i in combinations(range(3),k) for j in combinations(range(3),k)]
        G=s.groebner(m,*B,order='grevlex')
        assert (k==1 and G.contains(s.Integer(1))) or (k==2 and G.is_zero_dimensional)
    return lin+[rel]+eq,cols,det
