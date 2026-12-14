from eliminate import *
theta=s.Symbol('theta')
def red(v):
    return v.applyfunc(lambda w:s.rem(s.expand(w),theta**3-2,theta))
X=3*theta/2
T=-3*theta**2/2
def lift(V):
    sub=dict(zip(z,V))
    def at(M):return red(M.xreplace(sub))
    assert not any(at(G))
    h=at(R+nonlin)
    u=s.zeros(15,1)
    u[4]=-(K.T*h)[13]/2
    u[13]=-(K.T*h)[4]/2
    b2=at(b)
    c3=red(at(c)+K*u)
    h=red(h+F*u-s.Matrix([(b2.T*g*K*u)[0] for g in H]))
    d4=L*h
    assert J*d4==h
    return [b2,c3,d4]
v=[0,X,X,0,0,0,0,0,0,T,0,0,0]
old=lift(v)
print('original',[o.todok() for o in old])
for q in [[1,0,0,1,1,1,1,1,1,0,3,4,1],[0,0,0,0,0,0,0,0,0,0,3,4,0]]:
    new=lift([i+j for i,j in zip(v,q)])
    print('rival',[o.todok() for o in new])
    triples=[]
    for n,(u,w) in enumerate(zip(new,old),2):
        for a0 in (275 if n==4 else 1)*12**n*(u-w):
            triples.extend(s.expand(a0).coeff(theta,j) for j in range(3))
    if all(x.is_Integer for x in triples):
        Path('rival.txt').write_text(' '.join(map(str,triples))+'\n')
        break
else:raise AssertionError
