import re,sys,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
trial=Path(sys.argv[1])
pat=r'(?<![\w.])[-+]?(?:\d+\.\d*|\.?\d+)(?:e[-+]?\d+)?(?![\w.])'
for f in ('bubble.log','dispersion.csv','cost.log','port.log','port.csv','vacuum.log','running.log','color.log'):
    a,b=[(p/f).read_text() for p in (root,trial)]
    assert re.sub(pat,'#',a)==re.sub(pat,'#',b),f
    u,v=[np.array(re.findall(pat,s),float) for s in (a,b)]
    assert np.allclose(u,v,rtol=2e-6,atol=1e-8),f
    print('Verified',f)
t=np.genfromtxt(trial/'dispersion.csv',delimiter=',',names=True)
assert len(t)==48 and (t['spread']<.01).sum()==24
assert np.all((t['spread']<.01)==(t['tilt']==0))
assert np.all((t['Z']>0)&(t['E']<t['lower_threshold']))
assert np.all((t['M']>0)&(t['M']<4*np.arcsinh(t['m'])))
assert np.all(np.isnan(t['vAuxSingular'])==((t['tilt']>0)&(t['P_over_E0']==2)))
assert len(np.loadtxt(trial/'port.csv',delimiter=',',skiprows=1))==81
