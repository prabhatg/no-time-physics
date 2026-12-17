"""No Mathematica evaluation. Charge parsing adapted from LAW-0152."""
import re,json,csv,hashlib,gzip
from pathlib import Path
def js(x):return json.loads(x.replace('{','[').replace('}',']'))
def parse(path):
 b=Path(path).read_bytes()
 if b.startswith(b'\x1f\x8b'):b=gzip.decompress(b)
 assert hashlib.sha256(b).hexdigest()=='ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991'
 s=''.join(b.decode('latin1').split())
 geo={i:js(c) for i,c in re.findall(r'Num->(\d+),.*?Conf->({.*?}),Symmetries',s.split('cicys=')[1].split('linemodels=')[0])}
 def split(t):
  depth=0
  for j,x in enumerate(t):
   if x=='{':
    if depth==1:k=j
    depth+=1
   if x=='}':
    depth-=1
    if depth==1:yield t[k:j+1]
    if depth==0:return
 g=list(split(s.split('cicys=')[1].split('Num->7447,')[1].split('Symmetries->')[1]))[1]
 a,b,c,*_=split(g)
 def sign(n):return [[(-1)**i*int(i==j) for j in range(n)] for i in range(n)]
 def swap(n):return [[int(i==(j^1)) for j in range(n)] for i in range(n)]
 assert js(next(split(a)))==[sign(10),swap(10)]
 assert js(c)==[sign(2),swap(2)]
 rows=[]
 for i,r in enumerate(s.split('linemodels=')[1].split('{Num->')[1:],1):
  def arg(a,b):return r.split(','+a+'->',1)[1].split(','+b+'->',1)[0]
  code='.'.join(map(str,js(r.split(',LineSum->')[0])))+'.'+re.search('ModelNumber->([0-9]+)',r)[1]
  L=js(arg('LineSum','IsSM'))
  flag=arg('IsSM','C2')
  if ',DownSpec->' not in r:
   rows.append([str(i),code,{'True':'block','False':'nonSM'}.get(flag,'unknown'),L,[],[],[],[],[]])
   continue
  assert flag=='True'
  d=arg('DownSpec','HPairs')
  def labels(name):
   return [a.replace(',','') for m,a in re.findall(r'(?:(\d+)\*)?Subscript\['+re.escape(name)+r',([1-5](?:,[1-5])?)\]',d) for _ in range(int(m or 1))]
  t,f,h,u=[labels(n) for n in ('"10"','OverBar["5"]','"H"','OverBar["H"]')]
  assert len(t)==len(f)==3 and sorted(h)==sorted(u) and len(h)==int(arg('HPairs','EDownSpec'))
  if i==1788:
   assert code=='7447.4.2.3'
   assert js(arg('WLine','EquivStr'))==[[0,0],[0,1]] and js(arg('EquivStr','DownSpec'))==[[0,0]]*5
  x,y=[],[]
  for m in re.finditer(r'Subscript\["S",([1-5]),([1-5])\]',d):
   end=d[m.end():]
   assert end.startswith((',','}','*(','*Subscript['))
   (y if end.startswith('*') else x).append(m[1]+m[2])
  assert len(x+y)==len(set(x+y))==d.count('Subscript["S",')
  rows.append([str(i),code,'SM',L,t,f,h,sorted(x),sorted(y)])
 assert len(rows)==2113
 # write repeated bundles and charge patterns only once
 parts=[];out=[]
 for i,code,source,L,*a in rows:
  data=[L,*a]
  if data not in parts:parts.append(data)
  out.append([i,code,source,parts.index(data)])
 return json.dumps([{i:geo[i] for i in sorted(set(r[1].split('.')[0] for r in rows))},parts,out],separators=(',',':'))+'\n'
def read():
 geo,parts,rows=json.loads(Path('inputs.json').read_text())
 for i,code,source,j in rows:
  yield i,code,source,geo[code.split('.')[0]],*parts[j]
 # LAW-0155 ordering. S23 is optional in the larger family.
 for tag,S in [('wall',['21','41','43']),('joined',['21','25','41','43']),('larger',['21','23','25','41','43'])]:
  yield tag,'LAW-0155','control',[[2]]*4,list(zip((-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1))),list('224'),['25','45','45'],['24'],S,[]
if __name__=='__main__':
 import sys
 print(parse(sys.argv[1]),end='')
