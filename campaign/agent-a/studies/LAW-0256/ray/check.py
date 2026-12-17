from flint import arb as R,ctx
import z3 as z
data=[s.split() for s in open('test.log').readlines()[1:]]
other=[s.split() for s in open('transfer.log')]
for bits in [128,192]:
 ctx.prec=bits
 def val(x):return R(x,'1e-10')
 fine=data[13:]
 assert all(abs(val(s[8]))<R('5.7e-8') and abs(val(s[10]))<R('2.1e-9') for s in fine)
 assert all(abs(val(s[18]))>R('.06') for s in fine)
 print(bits,'halving',sum(2*abs(val(s[16])) < abs(val(s[13])) for s in fine[:10]))
 for tol in ['.1','.01']:
  print(bits,tol,'transfer',sum(abs(val(s[-1]))<R(tol) for s in other))
 print(bits,'coarse loss shift bound',max(float(abs(val(a[12])/val(b[12])-1).upper()) for a,b in zip(data[:13],fine)))
s=z.Solver();v=z.Real('v')
s.add(v<=z.RealVal('1.01')*z.RealVal('.03280'),v>=z.RealVal('.99')*z.RealVal('.03553'))
assert s.check()==z.unsat;print('shell_common',s.check())
u,p,t=z.Reals('u p t')
s=z.Solver();s.add(u>0,p>0,t>0,-u*t+p>0)
assert s.check()==z.sat;print('slope_reversal',s.check());print(s.model())
s=z.Solver();s.add(t>0,p>0,u==p-t,u>p)
assert s.check()==z.unsat;print('traceless_loss',s.check())
