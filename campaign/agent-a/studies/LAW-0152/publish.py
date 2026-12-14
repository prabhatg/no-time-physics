"""Join first-failure records. Separate finite-light interpretation."""
from scan import *
def read(name):return list(csv.DictReader(open(name+'.csv')))
z={r['row']:r for r in read('refined')}
a=read('models')
p=writer('decision.csv','row model status first allListedFirst upperUp upperDown earliestTFF earliestTTTF finite')
c=Counter()
for r in a:
 i=r['row']
 if i not in z and i!='TQ':
  p.writerow([i,r['model'],r['status'],r['first']]+['']*6)
  continue
 first=z[i]['first'] if i in z else r['first']
 if i in z:c[first]+=1
 finite='possible' if first=='d' else 'fails'
 p.writerow([i,r['model'],'CONDITIONAL' if '|' in first else 'VERIFIED',first,r['upperFirst'],r['maxUp'],r['maxDown'],r['minTFF'],r['minTTTF'],finite])
assert len(a)==2114 and sum(c.values())==2012
print('Oxford correlated first gates',sorted(c.items()))
p.writerow(['J','5273.2.500','CONDITIONAL','a_down|b','b',3,3,1,0,'fails'])
for name,arrows in [('all','12 41 51 43 53 45 54 32 24 25'),('even','43 53 45 54 32 24 25'),('A','43 45 54 32 25'),('B','53 45 54 32 24')]:
 f=score(tuple('345'),('12',)*3,('34','35','45'),tuple(arrows.split()),('34','34'))
 print('2544',name,arrows,f)
 assert f[8]=='0'
 p.writerow(['D'+name,'2544.2','CONDITIONAL',f[0],f[0],*f[3:5],*f[7:9],'fails'])
w=writer('finite.csv','row model T F H S firstHolomorphicFailure')
for r in read('charges'):
 if r['row'] in z and z[r['row']]['first']=='d':
  w.writerow([r[k] for k in ['row','model','T','F','H','S']]+['d'])
g=writer('unresolved-gut.csv','geometry order entry T F required exampleH witnessRelation')
cnt=0
for r,a in zip(read('gut'),read('index'),strict=True):
 assert all(r[x]==a[x] for x in ['geometry','order','entry'])
 if r['envelope']=='open':
  cnt+=1
  g.writerow([a[k] for k in ['geometry','order','entry','T','F','required']]+[r['exampleH'],r['witnessRelation']])
assert cnt==1257
w=writer('weak.csv','row model S TFF TTTF common')
for r in read('completions'):
 if r['bareB']=='PASS':
  w.writerow([r[k] for k in ['row','model','S','TFF','TTTF','common']])
