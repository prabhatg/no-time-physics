from critical import *
for l,end,threshold in [(l0,4.6796875,A('.351')),(A(5)/27,4.359375,A('.332'))]:
    todo=[(0.,end)]
    trials=0
    while todo:
        left,right=todo.pop()
        trials+=1
        d=A((left+right)/2,(right-left)/2)
        g=geometry(d,l)
        if g:
            y,w,D,x,L,load=g
            m=mats(g)
            if (right<=1 or all(k<1 for k in w)) and all(t>0 for t in m[0]) and pd(m[2]) and pd(m[3]) and pd(evalq(m,threshold**2*x/3)):
                continue
        if right-left <1e-11 or trials>100000:
            raise ValueError(left,right,g,m)
        mid=(left+right)/2
        todo.extend([(left,mid),(mid,right)])
    print('end bound subdivisions',end,threshold,trials)
    d,lower,lo,hi=(A('4.6778'),A('.3506'),803,2645) if end>4.5 else (A('2.34'),A('.330'),42,2433)
    g=geometry(d,l)
    M=evalq(mats(g),lower**2*g[3]/3)
    assert M[0]*M[1]-M[2]**2<0
    print('negative witness d, q/H',float(d),float(lower))
    DN=(A(hi)/lo).log()/4
    print('duration in e-folds and null phase ceilings',DN,threshold*DN)
    assert DN*threshold < (A('.105') if end>4.5 else A('.337'))
    assert geometry(A(1),l)[-1]<lo
