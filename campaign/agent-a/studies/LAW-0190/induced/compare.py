import re,sys,numpy as np
x,y=[open(f).read() for f in sys.argv[1:]]
p=r'[+-]?(?:(?:[0-9]+\.)?[0-9]+)(?:e[+-]?[0-9]+)?'
assert re.sub(p,'#',x)==re.sub(p,'#',y)
a,b=[np.array(re.findall(p,f),float) for f in (x,y)]
np.testing.assert_allclose(a,b,rtol=2e-6,atol=5e-8)
