"""Correlate opposite formal arrows by the character index on the quotient."""
from gut import *
from scan import subsets,score
import csv
def main():
 s=read('sms202.m','ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991').split('linemodels=')[1]
 gs={i:idx(geo) for i,m,geo,L in data()}
 w=writer('refined.csv','row model forced optionalPairs first maxUp maxDown')
 c=Counter()
 for row,r in zip(csv.DictReader(open('charges.csv')),s.split('{Num->')[1:]):
  if not row['T']:continue
  T,F,H,S,O,p=[tuple(row[k].split()) for k in ('T','F','H','S','uncertain','preferred')]
  i,m=map(int,row['model'].split('.')[:2])
  L=np.array(ls(get(r,'LineSum','IsSM'))).T
  u,v=zip(*combinations(range(5),2))
  z=-gs[i](L[:,None,:]-L[None,:,:])
  assert not (z%m).any()
  required={str(a+1)+str(b+1) for a,b in zip(*np.where(z>0))}
  assert required<=set(S+O),(i,row,required)
  forced=required|set(S)
  free=set(O)-required
  for edge in list(free):
   if edge[::-1] in S and edge[::-1] not in required:
    forced.add(edge);free.remove(edge)
  groups={''.join(sorted(e)) for e in free}
  options=set()
  for sub in subsets(sorted(groups)):
   supp=tuple(sorted(forced|{e for e in free if ''.join(sorted(e)) in sub}))
   result=score(T,F,H,supp,p)
   options.add(result[0])
  first='|'.join(sorted(options))
  c[first]+=1
  w.writerow([row['row'],row['model'],' '.join(sorted(forced)),' '.join(sorted(groups)),first,*result[3:5]])
 print('CONDITIONAL correlated completions',sorted(c.items()))
if __name__=='__main__':main()
