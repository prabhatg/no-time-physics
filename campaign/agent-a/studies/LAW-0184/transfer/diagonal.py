import numpy as np
from z3 import Reals, Solver, unsat
s=2*np.pi*np.arange(4096)/4096
def fmt(*a):return ' '.join('%.10g'%x for x in a)
for m in [0,.1]:
    print('m q E phaseReal phaseImag ratioReal ratioImag')
    for q in [np.pi,np.pi/2,np.pi/4,np.pi/8]:
        p=np.array([s+q,s,s,s])
        h=3+np.exp(1j*q)
        M=8+m*m
        E=np.arccosh(M/(2*abs(h)))
        phase=np.exp(1j*q)*(h.conjugate()/abs(h))**4
        z=phase*np.exp(-4*E)
        d=np.exp(1j*p)-1
        a=(abs(d)**2).sum(axis=0)
        assert abs(a+m*m-M+2*np.real(np.exp(1j*s)*h)).max()<1e-12
        k=1/(a+m*m)
        for t in range(4):
            calc=(np.exp(1j*t*p.sum(axis=0))*k).mean()
            assert abs(calc-z**t/np.sqrt(M*M-4*abs(h)**2))<1e-11
        print(fmt(m,q,E,phase.real,phase.imag,z.real,z.imag))
        if m==0:
            # Difference of two paths along d14 and d23, written in bond variables.
            w=np.exp(1j*(p[0]-p[3]))
            u=np.exp(1j*(p[1]-p[2]))
            J=np.array([1-u,w-1,-(w-1)*u,-(1-u)*w])
            assert abs(np.sum(J*d,axis=0)).max()<1.e-12
            # d*d-dagger projected out, which also cancels at arbitrary gauge parameter.
            JJ=(abs(J)**2).sum(axis=0)
            assert abs(JJ-2*abs(np.exp(1j*q)-1)**2).max()<1e-12
            for xi in [0.,1.,3.]:
                K=(JJ+(xi-1)*abs((J*d).sum(axis=0))**2/a)/a
                assert abs((np.exp(1j*p.sum(axis=0))*K).mean()/K.mean()-z)<1e-11
print('q continuum_E_over_k phase_over_q^3')
for q in [1/4,1/16,1/64,1/256]:
    h=3+np.exp(1j*q)
    E=np.arccosh(4/abs(h))
    print(fmt(q,4*E/(np.sqrt(3)*q),(q-4*np.angle(h))/q**3))
assert abs(4*E/(np.sqrt(3)*q)-1)<1e-5
assert abs((q-4*np.angle(h))/q**3-1/16)<1e-5
# No real character of Z4 can remove a complex phase with a quarter-turn shift.
a,b=Reals('a b')
for label,conds in [('root4',[a*a+b*b==1,4*a*b*(a*a-b*b)==0,
                              7*a+24*b==0]),
                    ('additivity',[25*a==24,25*b==-7,a*a-b*b==-1,2*a*b==0])]:
    S=Solver()
    S.add(*conds)
    result=S.check()
    assert result==unsat
    print(label,result)
