import csv,itertools
data=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(open('scores.csv'))]
assert len(data)==96
print("weight", "X cap invH n speed gap cut | score cutScore spread separated binding ranges in millionths")
for m,x,c,j in itertools.product((0,1),(1,3),(1,0),(0,2,4,16)):
 a=[r for r in data if r["weight"]==m and (j or r["invH"]!=16) and r["X"]==x and r['cap']==c and (not j or r['invH']==j)]
 if not a:continue
 print(m,x,c,j,len(a),*[sum(r[k+'Pass'] for r in a) for k in ('speed','gap','cut')],end=' |')
 for k in ('score','cutScore','spread','separated','binding'):
  print('',min(r[k+'Lo'] for r in a)//10000,-(-max(r[k+'Hi'] for r in a)//10000),end='')
 print()
data=[r for r in data if not r["weight"] and r["invH"]!=16]
for k in ('kinetic','even','odd','separated','coupled','binding'):
 print(k,'positive',sum(r[k+'Lo']>0 for r in data),'negative',sum(r[k+'Hi']<0 for r in data))
