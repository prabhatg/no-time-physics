from mix import *
with open('sparse.h','w') as h:
 print('void assemble(int *p,int A[14][15]) {',file=h)
 for i,r in enumerate(mons):
  m,b=mats({t:1 for t in [r,dual(r)]})
  for (x,y),k in m.col_join(b[0]).todok().items():print(f'A[{x}][{y}]+={k}*p[{i}];',file=h)
 print('}',file=h)
print([i for i,r in enumerate(mons) if 1 not in r])
