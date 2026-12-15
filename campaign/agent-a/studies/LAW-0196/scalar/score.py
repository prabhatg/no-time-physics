"""Arb kinematics and periodic comparison. Z3 checks interval trends."""
import csv, sys
from fractions import Fraction as F
from flint import arb
import z3
from periodic import cert,decimal,S,T

def sub(a,b):
    return a[0]-b[1],a[1]-b[0]

def div(a,b):
    assert b[0]*b[1]>0
    v=[x/y for x in a for y in b]
    return min(v), max(v)

def prod(a,b):
    v=[x*y for x in a for y in b]
    return min(v), max(v)

def trend(ys):
    x,y,z=z3.Reals('S3 S5 S7')
    solver=z3.Solver()
    for a,(lo,hi) in zip((x,y,z),ys):
        solver.add(lo<=a,a<=hi)
    assert solver.check()==z3.sat
    def proves(p):
        return solver.check(z3.Not(p))==z3.unsat
    def test(a,b):
        return '+' if proves(a>b) else '-' if proves(a<b) else '?'
    gap=F(11,10)
    status='persistent' if proves(z3.And(y>gap,z>gap)) else '?'
    signs=[test(y,x),test(z,y),test(z,x),status]
    absent=['']*4
    if not proves(5*z3.Abs(z-y)<4*z3.Abs(y-x)):
        return signs+absent
    a,b,c=ys
    dz=sub(c,b)
    r=div(dz,sub(b,a))
    assert min(r)>-F(4,5) and max(r)<F(4,5)
    d=prod(dz,div(r,sub((1,1),r)))
    ext=(c[0]+d[0],c[1]+d[1])
    def dec(x,hi):
        return decimal(arb(x.numerator)/x.denominator,hi)
    return signs+[dec(r[0],False),dec(r[1],True),dec(ext[0],False),dec(ext[1],True)]

def speed(row,r):
    for a in ['dG','dE','radius']:
        assert row[a]==r[a]
    free=int(r['free'])**2-S*S
    def sq(g,k):
        return (int(g[k+'2Lo'])**2-int(g[k+'0Hi'])**2,
                int(g[k+'2Hi'])**2-int(g[k+'0Lo'])**2)
    v=[(free,free),sq(r,'B'),sq(r,'G'),sq(row,'E')]
    lo,hi=zip(*v)
    assert min(lo)>0
    if max(lo)*10000>min(hi)*10201:return 0
    if max(hi)*10000<=min(lo)*10201:return 1
    return '?'

rows={}
lines={tuple(int(r[k]) for k in ('L','invH','X')):r for r in csv.DictReader(open(sys.argv[4]))}
tight={int(r['L']):r for r in csv.DictReader(open(sys.argv[3]))}
with open(sys.argv[1]) as data,open(sys.argv[2],'w') as res:
    out=csv.writer(res,lineterminator='\n')
    out.writerow('L invH X regime kappaLLo kappaLHi rawLo rawHi ratioLo ratioHi speedPass gapPass clockPass periodicLo periodicHi'.split())
    for row in csv.DictReader(data):
        L,J,X=[int(row[i]) for i in ['L','invH','X']]
        if J==1 and X>=5 and L in tight:
            a=tight[L]
            assert row['dG']==row['dE']==a['d'] and row['radius']==a['radius']
            for k,f in [('E0Lo',max),('E2Hi',min)]:
                row[k]=str(f(int(row[k]),int(a[k])))
            for k in ['E0','E2']:
                assert int(row[k+'Lo'])<=int(row[k+'Hi'])
        row['speedPass']=speed(row,lines[L,J,X])
        c=cert(row)
        def n(k):return arb(int(row[k]))/S
        def f(a,b):
            return (n('T2'+a)-n('E2'+b))/(T-(4+n('E0'+a)**2).sqrt())
        raw=[decimal(f('Lo','Hi')),decimal(f('Hi','Lo'),True)]
        out.writerow([L,J,X,*c[6:9],*raw,*c[11:13],*c[15:20]])
        key=(L,J,X)
        assert key not in rows
        rows[key]=tuple(map(F,c[11:13]))
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('L invH d53 d75 d73 excess57 rLo rHi conditionalLo conditionalHi'.split())
for L,J in sorted(set(k[:2] for k in rows)):
    out.writerow([L,J,*trend([rows[L,J,X] for X in [3,5,7]])])
