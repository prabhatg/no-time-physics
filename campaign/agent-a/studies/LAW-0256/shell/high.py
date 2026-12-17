exec(open('test.py').read().split("print('base'")[0])
L=128
for d in [10.25,9.]:
 for A in ([.0001,-.0001,.001,-.001] if d>10 else [.001]):
  _,_,row=evolve(L,d,A,False)
  print(*['%.12g'%x for x in row],flush=True)
