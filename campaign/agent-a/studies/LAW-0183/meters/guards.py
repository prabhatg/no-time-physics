"""Exact finite statements only."""
from z3 import Real, RealVal as Q, Or, SolverFor, unsat, sat
def prove(name,cond,bad,kind='QF_LRA'):
    s=SolverFor(kind)
    s.add(*cond)
    assert s.check()==sat
    s.add(bad)
    assert s.check()==unsat
    print(name,'consistent; counterexample UNSAT')
def certify(g,w,lo,hi):
    X=[[Real('x%d%d'%(i,j)) for j in range(4)] for i in range(4)]
    Y=[[Real('y%d%d'%(i,j)) for j in range(4)] for i in range(4)]
    loss=[Q(a)/100 for a in [8,48,48,88]]
    def comm(Z,i,j):
        return Q(g)/2*(Z[i^2][j]-Z[i][j^2])+Q(w)/2*(Z[i^1][j]-Z[i][j^1])
    eq=[]
    for i in range(4):
        for j in range(4):
            d=(loss[i]+loss[j])/2
            eq.extend([d*X[i][j]-comm(Y,i,j)==int(i==j==0),d*Y[i][j]+comm(X,i,j)==0])
    asym=Q('.4')*(X[1][1]-X[2][2])
    prove('gap '+w+' asym in ['+lo+','+hi+']',eq,Or(asym<Q(lo),asym>Q(hi)))
certify('.774426944539','.774426944539','0','0')
certify('.774426944539','.960289411229','.08758','.08759')
certify('.774426944539','.962423650','.08828','.08829')
# static Gram nuisance
s=Real('shear')
prove('gxy=.5', [2*s==1],Or(s>=1,s<=-1,36+32*s!=52,36-32*s!=20))
# Given collimated control click rate, can a distance-independent mask
# explain the fraction retained by normal-mode filtering at both marks?
u=Real('efficiency')
def mask(p,a):
    delta=u*Q(p)-Q(a)
    return [u>=0,u<=1,delta>=Q('-.0001'),delta<=Q('.0001')]
s=SolverFor('QF_LRA')
s.add(*mask('.365207075','.244079548'))
assert s.check()==sat
s.add(*mask('.131118598','.042910874'))
assert s.check()==unsat
print('constant mask SAT at 16, UNSAT jointly with 32')
# Radiation eraser normalization and restoration with recorded outcomes
h=Real('hit');v=Real('V');w=Real('cos')
a=h*(1+v)/2;b=h*(1-v)/2
p=a*(1+w)/2;m=a*(1-w)/2;r=b*(1-w)/2;t=b*(1+w)/2
prove('all outputs normalized, sign-corrected modulation', [h>0,h<=1,v>0,v<1,w>=-1,w<=1],
      Or(p<0,m<0,r<0,t<0,p+m+r+t!=h,p-m+r-t!=h*v*w,p-m-r+t!=h*w),'QF_NRA')
