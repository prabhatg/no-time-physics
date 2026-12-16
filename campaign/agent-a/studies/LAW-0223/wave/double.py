import numpy as np
import z3
import sympy as s
print('prior q=100 T bare,two,sum,passes 1%')
old=open('parent.log').read().splitlines()
for i,t in enumerate((1,3,6)):
    b=float(old[2*i+1].split()[3]);g=float(old[2*i+2].split()[1])
    print(t,g,b,round(g+b,8),abs(g+b-1)<.01)
p=np.genfromtxt('panels.csv',names=True,delimiter=',')
print('q T mean2 mean deficit sum SEM passes 1%')
for q in (100,400,1600):
    for t in (1,3,6):
        z=p[(p['q']==q)&(p['T']==t)]
        b=z['two']/(3*np.pi)
        d=1-z['bare']
        g=z['bare']+b
        assert (b<=z['bare']+1e-9).all()
        print(q,t,*(format(x,'.7g') for x in [b.mean(),d.mean(),g.mean(),g.std(ddof=1)/np.sqrt(len(z))]),abs(g.mean()-1)<.01)
# Check the independently integrated expected correction, allowing an arbitrary multiplier.
k=z3.Real('k')
for q in (100,400,1600):
    solver=z3.Solver()
    solver.add(k>=0)
    for line in open('mean.log'):
        a=line.split()
        if a[0]=='256' and int(a[1])==q:
            low,high,blo,bhi=map(z3.RealVal,a[3:7])
            solver.add(low+k*blo<=z3.RealVal('1.011'),high+k*bhi>=z3.RealVal('.989'))
    print('rounded envelope only',q,solver.check())
    assert solver.check()==z3.unsat
v,r,h=s.symbols("v r h",positive=True)
A=(v**2-r**2)/(1+v)
B=((h-1-v)**2-r**2)/(h*(1+v))
C=(h+1/h)/2
u=C-1
X,Y=A/2,B/2
N=(u-X-Y)**2-2*(u+2)*X*Y
assert s.factor((s.Matrix([A,B]).jacobian([v,r]).det()+2*r*(h*h-1)/(h*(1+v)**3)))==0
assert s.factor(N-(r/(1+v))**2*(C**2-1))==0
print('Jacobian and shape verified')
