from pathlib import Path
import sys,re,numpy as np
a,b=[Path(f).read_text() for f in sys.argv[1:]]
p=r'[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?'
assert re.sub(p,'#',a)==re.sub(p,'#',b)
assert np.allclose(*[np.array(re.findall(p,text),float) for text in (a,b)],rtol=2e-6,atol=1e-7)
