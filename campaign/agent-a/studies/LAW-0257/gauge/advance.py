from scipy.integrate import DOP853
with open('advance.h','w') as out:
 for i,row in enumerate(list(DOP853.A[1:])+[DOP853.B],1):
  lhs='u' if i<12 else 'z'
  s=''.join(f'+(dt*({w}))*k[{j}*d+a]' for j,w in enumerate(row) if w)
  print(f'for(int a=0;a<d;a++) {lhs}[a]=z[a]{s};',file=out)
  if i<12:print(f'rhs(u,k+{i}*d);',file=out)
 print('t+=dt;',file=out)
