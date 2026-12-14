"""Extract charges only. Do not execute Mathematica code."""
import hashlib,re,json,sys,gzip,csv
from collections import Counter
from pathlib import Path
def read(name,sha):
 p=Path(sys.argv[1])/name
 b=p.read_bytes() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes())
 assert hashlib.sha256(b).hexdigest()==sha
 return ''.join(b.decode('latin1').split())
def writer(name,names):
 f=open(name,'w')
 w=csv.writer(f,lineterminator='\n')
 w.writerow(names.split())
 return w
def ls(s):return json.loads(s.replace('{','[').replace('}',']'))
def get(r,k,n):return r.split(k+'->',1)[1].split(','+n+'->',1)[0]
def extract():
 s=read('sms202.m','ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991').split('linemodels=')[1]
 w=writer('charges.csv','row model source T F H S uncertain preferred')
 bins=Counter()
 for i,r in enumerate(s.split('{Num->')[1:],1):
  code='.'.join(map(str,ls(r.split(',LineSum->')[0])))+'.'+re.search('ModelNumber->([0-9]+)',r)[1]
  flag=get(r,'IsSM','C2')
  if ',DownSpec->' not in r:
   tag={'True':'block','False':'nonSM'}.get(flag,'unknown')
   w.writerow([i,code,tag]+['']*6)
   bins[tag]+=1
   continue
  assert flag=='True'
  spec=get(r,',DownSpec','HPairs')
  def fields(s,name):
   return [a.replace(',','') for m,a in re.findall(r'(?:(\d+)\*)?Subscript\['+re.escape(name)+r',([1-5](?:,[1-5])?)\]',s) for _ in range(int(m or 1))]
  t,f,h,u=[fields(spec,n) for n in ('"10"','OverBar["5"]','"H"','OverBar["H"]')]
  assert len(t)==len(f)==3 and sorted(h)==sorted(u) and len(h)==int(get(r,'HPairs','EDownSpec'))
  ph=get(r,'PhysHiggs','LineInfo')
  hp=fields(ph,'OverBar["H"]')+fields(ph,'"H"')
  assert len(hp)==2 and all(x in h for x in hp)
  a,b=[],[]
  for m in re.finditer(r'Subscript\["S",([1-5]),([1-5])\]',spec):
   end=spec[m.end():]
   assert end.startswith((',','}','*(','*Subscript['))
   edge=m[1]+m[2]
   (b if end.startswith('*') else a).append(edge)
  assert len(a+b)==len(set(a+b))==spec.count('Subscript["S",')
  assert bool(b)==('Subscript[rk,' in spec or 'Subscript[h,' in spec)
  bins['symbolic' if b else 'numeric']+=1
  w.writerow([i,code,'SM']+[' '.join(x) for x in [t,f,h,sorted(a),sorted(b),hp]])
 assert i==2113
 print('Oxford',bins)
 w.writerow(['TQ','7862.4.GUT25','1311.1941','2 2 5','24 45 45','25','21 23 24 51 53','','25 25'])
if __name__=='__main__':extract()
