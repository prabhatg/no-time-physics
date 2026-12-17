import csv
from pathlib import Path
n=10**12
logs=[row for row in Path('panel.log').read_text().splitlines() if not row.startswith('#')]
fits={}
pairs={}
fields={}
for tag,*numbers in csv.reader(logs):
    x=list(map(int,numbers))
    if tag=='fit':
        L,a,b,c,det,f,u=x
        assert a>0 and b>2*n and 0<c and 10*(c+1)<11*n
        assert det< -1 and f< -1 and u< -1
        fits[L]=c
    if tag=='field':
        L,z,z1,offset,j,t=x
        assert z>z1+1>1 and min(j,t)>0
        fields[L]=z
    if tag=='pair':
        L,k,p,delta,full=x
        assert p>0 and delta>0 and full>n//20
        assert p+1<n//20 if k==4 else p>n//20
        pairs[L,k]=p,full
assert list(fits)==list(fields)==[4,8,16,64,128]
assert [l for l,c in fits.items() if c>n]==[4]
assert all(c+1<n for l,c in fits.items() if l>4)
assert list(fields.values())==sorted(fields.values())
assert len(pairs)==10
with open('direct.csv') as stream:
    direct=list(csv.reader(stream))[1:]
    assert len(direct)==10
    for row in direct:
        L,add,k,z,h1,h2,p=map(int,row)
        assert 0<k<z<n//4 and max(h1,h2)<-1
        assert abs(pairs[L,4][add]-p)<=1
print('5 joint calibrations, 1 failed sufficient bound, 10 paired cases, 10 direct kinetic exclusions')
