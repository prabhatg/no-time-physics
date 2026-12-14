"""Compact descent audit. Optional arguments sms202.m and symmlst.txt trigger source verification."""
from pathlib import Path
from collections import Counter
import csv, io, hashlib, json, re, sys
import z3 as z
root=Path(__file__).resolve().parent
def parse(s):
    return json.loads(s.replace('{','[').replace('}',']'))
def sublists(s):
    depth=0
    for i,x in enumerate(s):
        if x=='{':
            if depth==1: start=i
            depth+=1
        if x=='}':
            depth-=1
            if depth==1: yield s[start:i+1]
            if depth==0: break
def data(file,sha):
    b=Path(file).read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return ''.join(b.decode('latin1').split())
def originals(sms,sym,ids):
    src=data(sms,'ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991')
    ref=data(sym,'cecc0431ad055b6c47eff78ff5f4dbca2c552c999782cd7e6bec071707be562a')
    geom={a.split(',')[0]:list(sublists(a.split('Symmetries->')[1]))
        for a in src.split('cicys=')[1].split('linebundles=')[0].split('{Num->')[1:]}
    normal=[re.match(r'\{\{(\d+),(\d+)\},',g).groups() for g in sublists(ref)]
    assert len(normal)==len(set(normal))==381
    raw=src.split('linemodels=')[1].split('{Num->')
    assert len(raw)==2114
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow('row model factors color weak twists tenMult distinct ambientHits'.split())
    for n,m in sorted(ids.items()):
        r=raw[n]
        def num(s):return parse(next(sublists('{'+r.split(s+'->')[1])))
        x,g,i,l=m.split('.')
        assert r.startswith('{'+','.join((x,g,i))+'},')
        assert re.search(r'ModelNumber->([0-9]+)',r)[1]==l
        entry=geom[x][int(i)-1]
        a,b=re.search(r'\},\{(\d+,\d+)\}\},\{True,\{([0-9,]+)\}\}',entry).groups()
        h=len(b.split(','))
        assert b==','.join(['2']*h) and a==g+','+str(h)
        def bits(seq):
            assert len(seq)==h and set(seq)<={0,1}
            return ''.join(map(str,seq))
        col,weak=map(bits,num('WLine'))
        twists=' '.join(map(bits,num('EquivStr')))
        co=num('GCoh')
        for block in co:
            assert len(block)==4
            assert all(len(v)==int(g) and len(set(v))==1 for v in block)
            assert block[2][0]==0
        t=' '.join(str(t[1][0]) for t in co)
        lines=list(zip(*num('LineSum')))
        cnt=len(set(lines))
        if n==243:
            assert lines[2]==lines[3] and twists=='00 00 00 00 00'
            assert num('GCohSing')[8][1]==[3,3,3,3]==num('GCohSing')[9][1]
        hits=' '.join(str(j) for xx,j in normal if x==xx)
        w.writerow([n,m,h,col,weak,twists,t,cnt,hits])
    return out.getvalue()

def run():
    path=root/'descent.csv'
    paths={int(r['row']):r for r in csv.DictReader((root.parent/'rows.csv').open())}
    ids={n:r['model'] for n,r in paths.items()}
    if len(sys.argv)>1:
        rebuilt=originals(*sys.argv[1:],ids)
        assert rebuilt==path.read_text()
    rows=list(csv.DictReader(path.open()))
    assert {int(r['row']):r['model'] for r in rows}==ids and len(ids)==len(rows)==305
    grouped=Counter()
    rivals=Counter()
    twists=Counter()
    for r in rows:
        x,g,i,_=r['model'].split('.')
        h=int(r['factors'])
        assert 2**h==int(g)
        assert i not in r['ambientHits'].split()
        assert r['color']=='0'*h and r['weak']=='0'*(h-1)+'1'
        grouped[x,h]+=1
        assert (r['distinct']=='5')==(x!='7862')
        t=list(map(int,r['tenMult'].split()))
        assert len(t)==5 and sum(t)==3
        ch=[int(v,2) for v in r['twists'].split()]
        assert len(ch)==5 and all(0<=v<2**h for v in ch)
        row=paths[int(r['row'])]
        assert [row['T'].split().count(str(j)) for j in range(1,6)]==t
        def twist(p):return ch[int(p[0])-1]^ch[int(p[1])-1]
        for j,fam in enumerate(row['F'].split(),1):
            diff=twist(fam)^twist(row['H'])
            rivals[bool(diff)]+=1
            bal=Counter(fam)
            for edge in row['R'+str(j)].split('.'):
                assert edge in (row['definite']+' '+row['formal']).split()
                bal[edge[0]]+=1
                bal[edge[1]]-=1
                diff^=twist(edge)
            assert diff==0 and bal==Counter(row['H'])
        def det(y):
            d=0
            for a in y:d^=a
            return d
        twists[h,det(ch)!=0]+=1
        normalized=[c^det(ch) for c in ch]
        assert det(normalized)==0
        assert all(ch[i]^ch[j]==normalized[i]^normalized[j] for i in range(5) for j in range(5))
    print('rows per (CICY, number of Z2 factors)',sorted(grouped.items()))
    print('rows per (number of factors, raw tuple xor nonzero)',sorted(twists.items()))
    print('generic ambient catalogue hits 0 /',len(rows))
    assert sum(rivals.values())==915
    print('raw twist differences before dressing',rivals[True],'of 915, after dressing 0')
    # Repeated identical lines at 7862. An up entry needs a determinant
    # of two fundamental columns. Antifundamentals cannot supply net +2.
    special=paths[243]
    assert special['T']=='2 2 2' and special['H']=='34' and special['F']=='12 12 12'
    assert sorted((special['definite']+' '+special['formal']).split())=='12 21 23 24 25 35 45 51'.split()
    a,b,c,d,y,p=z.Ints('s12 s21 s2B s25 sB5 s51')
    solver=z.Solver()
    solver.add(*[v>=0 for v in [a,b,c,d,y,p]])
    solver.add(a-b-p==0,-a+b+c+d==-2,y-c==2,d-y+p==0)
    assert solver.check()==z.sat
    solver.add(z.Or(a<2,y<2,p<2))
    assert solver.check()==z.unsat
    print('7862 up degree balances SAT, missing S12^2 or S51^2 or two B5 columns UNSAT')
    # One arbitrary generator. Test all integer dressings including singlet lifts.
    v=z.IntVector('Hd',5)
    f=z.IntVector('L',5)
    s=z.IntVector('S',5)
    c,w=z.Ints('color weak')
    # q(Hd) = q(L) + net q(S). Relax the directed graph to integer net charges.
    for name in ('bare','dressed'):
        hits=0
        for bits in range(32):
            solver=z.Solver()
            dot=lambda u: sum(a*((bits>>i)&1) for i,a in enumerate(u))
            solver.add(*[v[i]==f[i]+s[i] for i in range(5)])
            solver.add(sum(v)==2,sum(f)==2,*[z.And(a>=0,a<=1) for a in list(v)+list(f)])
            solver.add((dot(v)+w-dot(f)-w-(0 if name=='bare' else dot(s)))%2!=0)
            status=solver.check()
            assert status!=z.unknown
            hits+=int(status==z.sat)
        print(name,'Hd-L difference SAT settings',hits,'of 32')
        assert hits==(30 if name=='bare' else 0)
    Q,U,E,D,L,Hu,Hd=c+w,2*c,2*w,-c,-w,w,-w
    for op in [Q+U+Hu,Q+D+Hd,E+L+Hd,L+Hu,L+Q+D,E+L+L,U+D+D,3*Q+L,2*U+D+E]:
        solver=z.Solver()
        solver.add((3*c+2*w)%2==0,op%2!=0)
        assert solver.check()==z.unsat
    print('Wilson mismatch UNSAT for 9 SM operators')
if __name__=='__main__':run()
