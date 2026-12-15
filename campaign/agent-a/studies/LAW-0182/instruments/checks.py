"""Exact checks for rounded rational race input, and record symmetries."""
from z3 import *
from csv import DictReader
from fractions import Fraction as F
def test(name,res,*a):
    s=Solver()
    s.add(*a)
    actual=s.check()
    print(name,actual)
    assert actual==res
k,u,r,a,b,c=Reals('k u r a b c')
test('scaled stationarity of each real equation',unsat,k>0,k*u==1,r==-1,k*u*r!=-1)
test('shear SPD by square completion',unsat,Or(a!=0,b!=0),a*a+a*b+b*b<=0)
test('two distinct squared lengths with unchanged even records',sat,c==RealVal('.5'),a==100+96*c,b==100-96*c,a==148,b==52)
test('equal squared spans in shear',unsat,c==RealVal('.5'),100+96*c==100-96*c)
# K R + R K* = -rho where R=X+iY. No assumption of Hermitian R needed.
def race(tag,U):
    g,w=RealVal('.270065620')/2,RealVal('.604375587')/2
    x=[[Real(f'{tag}x{i}{j}') for j in range(4)] for i in range(4)]
    y=[[Real(f'{tag}y{i}{j}') for j in range(4)] for i in range(4)]
    h=[[0,w,g,0],[w,0,0,g],[g,0,0,w],[0,g,w,U]]
    d=[RealVal(t) for t in ('.04','.24','.24','.44')]
    eq=[]
    for i in range(4):
        for j in range(4):
            def comm(z):
                return Sum([h[i][l]*z[l][j]-z[i][l]*h[l][j] for l in range(4)])
            eq.extend([(d[i]+d[j])*x[i][j]-comm(y)==int(i==j==0),
                       (d[i]+d[j])*y[i][j]+comm(x)==0])
    pc,pp,pl=[Sum([x[j][j]*RealVal(t) for j,t in enumerate(row)])
              for row in [('0','0','.4','.4'),('0','.4','0','.4'),('.08',)*4]]
    test(tag+' existence',sat,*eq)
    test(tag+' normalization or positivity violation',unsat,*eq,Or(pc+pp+pl!=1,pc<=0,pp<=0,pl<=0))
    return eq,pc
e,p=race('base',0)
f,q=race('rival',1)
test('carrier difference outside (.02730,.02731)',unsat,*e,*f,Or(p-q<=RealVal('.02730'),p-q>=RealVal('.02731')))
rows={(int(t['W']),int(t['L']),int(t['y']),int(t['z'])):t for t in DictReader(open('spans.tsv'),delimiter='\t')}
for name in ('C_span','P_span','static_span'):
    values={k:F(t[name]) for k,t in rows.items() if k[2]!=5}
    err=[abs(v/(5 if y==3 else 10)-1) for (W,L,y,z),v in values.items()]
    drift=[abs(values[W,48,y,z]/v-1) for (W,L,y,z),v in values.items() if L==32]
    assert all(abs(v-values[W,L,y,-z])<F('1e-7') for (W,L,y,z),v in values.items())
    print(name,'pass',sum(e<F('.1') for e in err),'/',len(err),'max error %.7f max relative drift %.7f'%(max(err),max(drift)),'alarm',max(drift)>F('.05'))
