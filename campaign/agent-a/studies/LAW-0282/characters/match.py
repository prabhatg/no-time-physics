"""Post-hoc decomposition of the parent's nine responses."""
from pathlib import Path
import sympy as s
def read(file):
    return [line.split() for line in Path(file).read_text().splitlines() if line.strip()]
T=s.Matrix([list(map(s.Rational,z[2:])) for z in read('scan.log') if z[0]=='probe'])
assert T.shape==(9,5) and T.rank()==5
done=[]
for z in read('../d4.log'):
    if z[0]=='spokes':order=z[1]
    if z[0] in ['mid','end'] and z[1]=='uniform':
        mode=z[0]
        u=s.Matrix(list(map(s.Rational,z[2:11])))
        assert T[:,:2]*s.Matrix([u[0],u[4]-u[0]])==u
    if z[0]=='slopes':
        y=s.Matrix(list(map(s.Rational,z[1:10])))
        fit,=s.linsolve((T,y))
        a,b,c,d,e=fit
        assert T*s.Matrix(fit)==y and c==4*a and 2*e==-a
        print(order,mode,'A B C D E',*fit)
        done.append((order,mode))
assert done==[(n,m) for n in ['0','2','4'] for m in ['mid','end']]
