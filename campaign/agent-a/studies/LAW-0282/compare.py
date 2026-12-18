"""Free homogeneous control. One unoriented bond per pair of opposite rays."""
import sympy as s
from itertools import product
from d4 import tests
freud=[s.Matrix(v) for v in product([0,1],repeat=4) if any(v)]
proj=s.eye(4)-(1-1/s.sqrt(5))*s.ones(4,4)/4
assert s.simplify(proj.T*proj)==s.eye(4)-s.ones(4,4)/5
cube=[s.Matrix(v) for v in product([-1,0,1],repeat=4) if any(v) and next(t for t in v if t)!=-1]
for name,edges in [('coordinate',freud),('projected',[proj*v for v in freud]),('B4axial',[v for v in cube if v.dot(v)==1]),('B4full',cube),('D4long',[v for v in cube if v.dot(v)==2])]:
    ul=[];sl=[];fp=[]
    for n,h in tests:
        n=s.Matrix(n);h=s.Matrix(h)
        m=(h*h).trace()
        a=[s.expand(r.dot(h*r)/s.expand(r.dot(r))) for r in edges]
        z=[s.expand(n.dot(r)**2) for r in edges]
        ss=sum(a)
        ul.append(s.expand((640*sum(v*v for v in a)-1024*ss**2)/m))
        sl.append(s.expand((-160*sum(t*v*v for t,v in zip(z,a))+512*ss*sum(t*v for t,v in zip(z,a)))/(m*n.dot(n))))
        fp.append(1-h.trace()**2/m+2*(h.trace()*n.dot(h*n)-(h*n).dot(h*n))/(m*n.dot(n)))
    print(name,len(edges))
    print('uniform',*ul)
    print('slopes',*sl)
    assert s.Matrix([fp,sl]).rank()==2
    print('FP rank',2)
print('Fierz Pauli',*fp)
