from pathlib import Path
import re,sys,numpy as np
w=Path(sys.argv[1])
for item in ['walk.log','moment.log','bounds.csv','walk.csv','example.csv']:
    a,b=(f.read_text() for f in (Path(item), w/item))
    regex=r'(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?'
    assert re.sub(regex,'@',a)==re.sub(regex,'@',b)
    x,y=(np.array(re.findall(regex,s),float) for s in (a,b))
    assert np.allclose(x,y,atol=1e-10,rtol=(2e-5 if item.endswith('log') else 1e-7)),item
    print(item,'within tolerance')
