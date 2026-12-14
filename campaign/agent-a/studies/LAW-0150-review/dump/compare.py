"""Compare paired rows with tensors, independently expanding scalar polynomials."""
from fractions import Fraction as Q
import sys

def tensor(d):
    path={3:'cubic0111.csv',4:'full.dat'}.get(d,f'R{d}.dat')
    for line in open(path):
        j,*indices,v=line.split()
        yield int(j),list(map(int,indices)),Q(v)/(1 if d==3 else 12**d)

def check_column(line):
    target,rhs=line.split('/')
    m=list(map(int,target.split()[1:]))
    d=len(m)
    data=list(map(int,rhs.split()))
    expected=[Q(0)]*26
    for i,js,c in tensor(d):
        if js==m:expected[i]+=c
    assert data[0]==12**d and [Q(x,data[0]) for x in data[1:]]==expected
    assert any(expected)
    print('VERIFIED',m,[(j,str(v)) for j,v in enumerate(expected) if v])

def check_full(lines,fam):
    jet=[[Q(int(t),36**n*(55 if n==4 else 1)) for t in line.split()]
         for n,line in enumerate(open('balanced.txt'),1)]
    tangent=jet[0].copy()
    expected=[[Q(0)]*26 for n in range(8)]
    for d in range(3,8):
        if d==5:
            for b in jet:b[9]+=b[11];b[10]+=b[8];b[21]-=3*b[24]
        for i,js,c in tensor(d):
            a={0:-c if d==3 else c}
            for j in js:
                out={}
                for n,v in a.items():
                    for k,b in enumerate(jet,1):
                        if b[j] and k+n<8:out[k+n]=out.get(k+n,0)+b[j]*v
                a=out
            for k,v in a.items():expected[k][i]+=v
    T=[6,7,8,9,10,11,0,1,2,3,4,5,18,19,20,21,23,22,12,13,14,15,17,16,25,24]
    assert not any(any(row) for row in expected[:7])
    t=expected[7]
    M=[t[0],t[6],t[8]-t[10],t[11]-t[9],t[12],t[14],t[16]+4*t[20],
       t[18]+4*t[20]/3,t[24]+3*t[21]-4*t[20]]
    assert M==[0,0,0,53,Q(-14,3),7,Q(-149,2),-16,Q(-177,2)]
    assert 3*M[7]==-48
    assert sum(x*y for x,y in zip(tangent,t))==-218
    assert fam in ('17','34')
    if fam=='34':expected=[[r[j] for j in T] for r in expected]
    got={}
    for line in lines:
        if not line.startswith('R'):continue
        n,_,scale,*terms=line.split()
        got[int(n[1:])]=[Q(int(v),int(scale)) for v in terms]
    assert got=={n:expected[n] for n in range(2,8)},expected[7]
    print('VERIFIED balanced',fam,'all 26 rows through 7, separator -48, radial -218')

if __name__=='__main__':
    lines=sys.stdin.readlines()
    if len(sys.argv)==2:check_full(lines,sys.argv[1])
    else:
        cases=[line for line in lines if line.startswith('column ') and '/' in line]
        assert len(cases)==4
        targets=[[12,12,24,24,24,24], [12,12,24,24,24,24,24],
                 [12,16,16,16,18,18,24], [12,16,16,16,18,20,24]]
        for m,line in zip(targets,cases):
            assert list(map(int,line.split('/')[0].split()[1:]))==m
            check_column(line)
