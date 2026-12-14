"""Independent literature controls. Input directory contains sms202.m and GUTall.m, optionally gzipped."""
import gzip, hashlib, json, re, sys
from collections import Counter
from pathlib import Path

def read(name, digest):
    path = Path(sys.argv[1]) / name
    b = path.read_bytes() if path.exists() else gzip.decompress(Path(str(path)+'.gz').read_bytes())
    assert hashlib.sha256(b).hexdigest()==digest
    return ''.join(b.decode().split())

sms = read('sms202.m','ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991')
rows=sms.split('linemodels=')[1].split('Num->')[1:]
assert len(rows)==2113 and sum('HPairs->1,' in row for row in rows)==1568

def spectrum(t,f,h,s):
    fields=['"10",'+i for i in t] + ['OverBar["5"],'+','.join(j) for j in f]
    fields += ['"H",'+','.join(h),'OverBar["H"],'+','.join(h)]
    fields += ['"S",'+','.join(k) for k,m in s.items() for _ in range(m)]
    return Counter(fields)

def parse(row):
    cnt=Counter()
    if 'DownSpec->' in row:
        body=row.split('DownSpec->{')[1].split('}')[0]
        for n,k in re.findall(r'(?:(\d+)\*)?Subscript\[([A-Za-z"0-9,\[\]]+?\d)\]',body):
            cnt[k]+=int(n or 1)
    return cnt

def vec(str_):
    return json.loads(str_.replace('{','[').replace('}',']'))

for num,idx,rows45,equiv,charge in [
    (1,1638,[[0,1,0,-1,0],[0,-2,0,1,1],[0,0,-1,1,0]],2,
     spectrum('122',['12','15','25'],'12',{'12':1,'21':4,'13':4,'51':3,'23':2,'25':7})),
    (2,1637,[[0,0,-1,0,1],[1,-2,0,1,0],[0,0,1,-1,0]],5,
     spectrum('112',['15','15','25'],'25',{'12':8,'13':6,'14':2,'51':4,'24':4,'25':1,'35':6}))
]:
    r=rows[idx-1]
    assert r.startswith('{6770,2,2},') and 'WLine->{{0},{1}}' in r
    assert vec(r.split('LineSum->')[1].split(',IsSM')[0])==[[1,0,0,0,-1],[-2,1,1,0,0]]+rows45
    assert vec(r.split('EquivStr->')[1].split(',DownSpec')[0])==[[int(i==equiv)] for i in range(1,6)]
    assert parse(r)==charge
    print('VERIFIED 2507.03076 model',num,'sms202 row',idx,'model number',re.search(r'ModelNumber->(\d+)',r)[1])

gut=read('GUTall.m','94f091b7b839b1806bc6f2db29b090aafc8789b108d3add8e5c15f65203f3c9d')
tetra=vec(re.search(r'\{7862,4\}->(\{.*?\}\}\})',gut)[1])[24]
assert tetra==[[-1,-1,0,1,1],[0,-3,1,1,1],[0,2,-1,-1,0],[1,2,0,-1,-2]]
print('VERIFIED 1311.1941 (5.2) matches GUTall 7862 order 4 entry 25')

# Rival beyond the H1-only filter. The capital Phi charges are rows of V.
from sympy import Matrix
for j,(P,w) in enumerate([
    ([[1,0,0,0,-1],[-2,1,1,0,0],[0,1,0,-1,0],[0,-2,0,1,1],[0,0,-1,1,0]], [2,1,3,2,1]),
    ([[1,0,0,0,-1],[-2,1,1,0,0],[0,0,-1,0,1],[1,-2,0,1,0],[0,0,1,-1,0]], [3,2,3,1,1])],1):
    M=Matrix(P)
    d=M[:-1,:-1].det()
    assert abs(d)==1 and M.T*Matrix(w)==Matrix.zeros(5,1) and M*Matrix.ones(5,1)==Matrix.zeros(5,1)
    print('VERIFIED model',j,'unimodular minor',d,'positive relation',w)
    # Model 1: T1 T2 T2 F15. Model 2: T1 T1 T2 F25.
    # Neither monomial has three identical matter multiplets.
    raw = Matrix([2,2,0,0,1])
    h = M[1,:].T+M[3,:].T
    if j==1: h+=M[0,:].T
    assert raw+h==Matrix.ones(5,1)
    print('VERIFIED model',j,'dimension five charge permitted with',3 if j==1 else 2,'capital factors outside the leading small-VEV set')
