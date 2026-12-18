import itertools,collections
y=[0,3,5,6]
rows={1:'aaaa',2:'abab',3:'abca',4:'abcd'}
res=collections.Counter()
for k,row in rows.items():
  for supp in itertools.permutations(range(4),k):
    rest=[i for i in range(4) if i not in supp]
    for restord in itertools.permutations(rest):
      order=list(supp)+list(restord)
      lab=dict(zip('abcd',order))
      T=[y[o] for o in order]
      u=[T[j]^y[lab[row[j]]] for j in range(4)]
      cnt=0; mons=collections.Counter()
      for ls in itertools.product(supp,repeat=4):
        if len({y[l]^u[j] for j,l in enumerate(ls)})==4: cnt+=1; mons[tuple(sorted(ls))]+=1
      res[(k,cnt,tuple(sorted(mons.values())))]+=1
for k,v in sorted(res.items()): print(k,v)
