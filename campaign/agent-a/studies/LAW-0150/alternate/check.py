"""Read integer coefficients in Q[q]/(q^3-2) and integrate exactly."""
from fractions import Fraction as F
from itertools import product
targets=['X0','Y0','b01','b10','X1']
result={}
for line in open('second.log'):
    t=line.split()
    if t[0] not in targets:continue
    name,n,reverse=t[0],int(t[2]),int(t[4])
    key=(name,n,reverse)
    assert key not in result
    def val(label):
        i=t.index(label)+1
        return tuple(F(a,12**(n+1)) for a in map(int,t[i:i+3]))
    a,b,c=map(val,['bare','descent','sum'])
    assert tuple(u+v for u,v in zip(a,b))==c
    assert c==(0,-9 if n==5 and name=='X1' else 0,0)
    result[key]=(a,b,c)
assert set(result)==set(product(targets,range(1,6),range(2)))
def show(t):
    return '('+','.join(map(str,t))+')'
for name in targets:
    for rev in [0,1]:
        a,b,c=result[name,5,rev]
        print(name,'reverse',rev,'bare',show(a),'descent',show(b),'gradient',show([u/6 for u in c]))
for n,name,left,right in [(2,'b01',-14,-4),(5,'b01',-330,42),(5,'b10',4,-82)]:
    for r,expected in enumerate((left,right)):
        assert result[name,n,r][0]==(expected,0,0)
for r,expected in enumerate((-19,-23)):
    assert result['X1',5,r][0]==(0,F(expected,2),0)
print('50 derivative coefficients and eight bare controls matched')
