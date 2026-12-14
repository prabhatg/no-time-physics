"""Two archived degree-seven residues. Compare all rows, including zero rows."""
from family import *
from pathlib import Path
theta=s.Symbol('theta')
def red(Y):
    return Y.applyfunc(lambda u:s.rem(s.expand(u),theta**3-2,theta))
special={j:0 for j in X}
special[x]=special[y]=1
def sparse(d):
    return s.Matrix([d.get(j,0) for j in range(26)])
b2=sparse({2:3*theta/2,4:3*theta/2,7:-15*theta**2/4,17:-3*theta**2/2})
c3=sparse({23:-3*theta/2})
d4=sparse({3:18,5:10,19:14})
for which,m in [('original',1),('rival',275)]:
    if which=='rival':
        b2+=sparse({0:1,6:1,8:1,10:-1,9:-1,11:1,12:1,14:1,16:1,18:3,20:4,21:3,24:1})
        c3+=sparse({9:-2,7:-s.Rational(17,2),23:4,8:theta/2})
        d4+=sparse({7:-theta/2-s.Rational(17,2),9:s.Rational(183,55),13:-s.Rational(116,275),15:s.Rational(37,11),19:-9*theta**2/2,22:-theta/2,23:s.Rational(269,55)-3*theta/2,25:-s.Rational(34,55)})
    target=s.zeros(26,1)
    for line in (Path('../inputs')/(which+'.log')).read_text().splitlines():
        if not line.startswith('trace '):continue
        _,order,i,A,B,C=line.split()
        assert order=='7'
        target[int(i)]=(int(A)+theta*int(B)+theta**2*int(C))/(m*12**7)
    for n in range(4,8):
        Y=red(residual(n,b2,c3,d4).xreplace(special))
        zero(Y-(target if n==7 else s.zeros(26,1)))
    print(which,'all 26 rows matched through seven',a.xreplace(special).dot(Y))
