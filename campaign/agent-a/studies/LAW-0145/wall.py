from geometry import C,s,A,B,c,a,zero,dot
roots=[s.Matrix(v) for v in [[-2,2,0],[-2,0,2],[4,-2,-2]]]
D=[u.col_join(u) for u in roots]
x,y,p,q,h,k=s.symbols('x y p q h k')
P=p*roots[0]+q*roots[1];Q=h*roots[0]+k*roots[1]
X=x*A+y*B+P.col_join(Q)
G=s.Matrix([[dot(v,u) for u in roots[:2]] for v in roots[:2]])
assert G.det()==48
for V,u in zip(D,roots):
    assert s.expand(C(V,X,X)-2*dot(u,y*P+x*Q))==0
    assert c.dot(V)==0
print('primitive Gram',G,'FI vector',[c.dot(v)/2 for v in D])
def ample(J):
    for j in [0,3]:
        t,e,f=J[j:j+3,0];m=[-e]*3+[-f]*3
        assert min(m)>0 and t>2*max(m) and 2*t>5*max(m)
for h0 in [0,-s.Rational(1,40)]:
    J=X.subs({x:2,y:1,p:s.Rational(1,20),h:h0,q:0,k:0})
    ample(J)
    slopes=[C(v,J,J) for v in D]
    assert slopes==([0]*3 if h0 else [s.Rational(i,5) for i in [-4,2,2]])
    print('Kahler',list(J),'slopes',slopes)
