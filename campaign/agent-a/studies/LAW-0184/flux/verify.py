import z3 as z
import numpy as np
r,f,d,t,k=z.Ints("r f d t k")
def check(name,*p,sat=False):
    s=z.Solver()
    s.add(*p)
    result=s.check()
    print(name,result)
    assert result==(z.sat if sat else z.unsat)
check('frozen total',d!=0,t+d==t)
check('discharge',d==-1,k==t+d,k!=t,sat=True)
check('external compensation',k==-d,t+d+k!=t)
check('uniform branch',r<=f,-r<=d,z.If(f+d>=0,f+d,-f-d)-f!=d)
check('no half periodic lift',2*k==5)
check('half lift',2*k==20,sat=True)
A=np.loadtxt('ring.log',skiprows=1)
assert len(A)==80
for F in [0,2,5,10,20]:
    z0=A[(A[:,4]==F)&(A[:,5]==.25)]
    assert len(z0)==4 and np.all((z0[:,6]>.15)&(z0[:,6]<.16))
    assert abs(z0[-1,6]-z0[-2,6])<.0001 and z0[-1,10]<.001
    print(F,'leak R4 R5 quarter delay',*(f'{x:.8f}' for x in z0[-2:,6]))
B=np.loadtxt('magnetic.log',skiprows=2)
assert len(B)==20 and np.all(B[:,3]*(B[:,3]+B[:,4])>0)
print('fixed background determinant signs retained')
