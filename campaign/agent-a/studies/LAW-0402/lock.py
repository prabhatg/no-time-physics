"""Reproduce the two frozen branches before loading the ATLAS score."""
from predict import inputs, sample, np
d=inputs(seed=401)
c=sample(d)
s=sample(d,split=True)
for name,a,ref in [('common',c,[170.090667,177.890983,186.003258]),
                   ('split',s,[168.711885,177.792633,187.268233])]:
    q=np.quantile(a[:,0],[.025,.5,.975])
    assert len(a)==8192 and max(abs(q-ref))<6e-7 and np.min(a[:,8])>0
    print(name,len(a),'0 failed',*('%.6f'%x for x in q))
np.savez('locked.npz',d=d,c=c,s=s)
