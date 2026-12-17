exec(open('test.py').read().split("print('base'")[0])
print('L d A actual firstError secondError t1 t2 slope secondDerivative')
for L in [16,32,64]:
 for d in [10.25,9.]:
  rate,line,row=evolve(L,d,0.,True)
  y,p,D,V,_,_,E,W=line(fall)
  H=3/(R+fall)
  a=-H*v; jerk=(-1+H**2/3)*v-H*a
  t1=-D/v;t2=-(E+2*t1*V+a*t1*t1)/v
  dv=V+a*t1
  ddv=W+2*line(fall,1)[3]*t1+jerk*t1*t1+a*t2
  second=-32*(dv*dv+v*ddv)
  for A in [.0001,-.0001,.0003,-.0003,.001,-.001]:
   if L==64 and d==9. and abs(A)<.001:continue
   _,_,row=evolve(L,d,A,False)
   err=base+rate*A-row[4]
   print(*['%.12g'%x for x in [L,d,A,row[4],err,err+second*A*A/2,t1,t2,rate,second]],flush=True)
