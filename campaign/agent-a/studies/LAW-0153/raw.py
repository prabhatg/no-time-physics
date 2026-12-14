"""Static extraction only. Never evaluate database expressions."""
from paths import *
import gzip,re,json,hashlib,sys
from pathlib import Path
def mat(x):return json.loads(x.replace('{','[').replace('}',']'))
def signed(M):
 assert all(sum(map(abs,t))==1 for t in M) and all(sum(map(abs,t))==1 for t in zip(*M))
 return [next((j+1)*v for j,v in enumerate(t) if v) for t in M]
def main():
 p=Path(sys.argv[1])/'sms202.m'
 b=p.read_bytes() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes())
 assert hashlib.sha256(b).hexdigest()=='ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991'
 s=''.join(b.decode('latin1').split())
 l=s.split('linemodels=')[1].split('{Num->')
 geo={};bundle={}
 w=write('inputs','row model pattern equiv formalCharacter invariantMultiplicity')
 for r in read('rows'):
  i,m,n,num=r['model'].split('.')
  a=l[int(r['row'])]
  assert a.startswith('{'+','.join([i,m,n])+'},') and re.search('ModelNumber->([0-9]+)',a)[1]==num
  L=mat(a.split('LineSum->')[1].split(',IsSM')[0])
  c=mat(a.split('EquivStr->')[1].split(',DownSpec')[0])
  g=r['pattern']
  k=i+'.'+n
  if k not in geo:
   t=s.split('cicys=')[1].split('Num->'+i+',')[1]
   Q=mat(t.split('Conf->')[1].split(',Symmetries')[0])
   geo[k]=dict(Q=Q)
   if r['formal'] or g=='P01':
    from physical.descent import sublists
    entry=list(sublists(t.split(',Symmetries->')[1]))[int(n)-1]
    parts=list(sublists(entry))
    J=mat(next(sublists(parts[0])))
    R=mat(parts[2])
    assert len(J)==len(R) and 2**len(J)==int(m)
    geo[k].update(X=list(map(signed,J)),K=list(map(signed,R)))
    if g=='P01':geo[k].update(lines=L)
  e=r['formal'].split();char='-'
  if e:
   x,y=map(int,e[0])
   char=''.join(str(a^b) for a,b in zip(c[x-1],c[y-1]))
   v=[t[x-1]-t[y-1] for t in L]
   entry=dict(geometry=i,arrow=e[0],degree=v)
   if entry not in bundle.setdefault(g+"."+i,[]):bundle[g+"."+i].append(entry)
  ds=a.split(',DownSpec->')[1].split(',HPairs')[0]
  mult={}
  for a1 in re.finditer(r'(?:(\d+)\*)?Subscript\["S",(\d),(\d)\]',ds):
   label=a1[2]+a1[3]
   if ds[a1.end()]=='*':
    assert label in e
    continue
   mult[label]=int(a1[1] or 1)
  assert sorted(mult)==r['definite'].split()
  w([r['row'],r['model'],g,' '.join(''.join(map(str,z)) for z in c),char,' '.join(a+'='+str(b) for a,b in sorted(mult.items()))])
 for g,z in bundle.items():assert len(z)==1,(g,z)
 Path('actions.json').write_text(json.dumps([geo,{g:z[0] for g,z in bundle.items()}],sort_keys=True,indent=1)+'\n')
 print('VERIFIED 305 row extractions',len(bundle),'symbolic patterns',len(geo),'actions/configurations')
if __name__=='__main__':main()
