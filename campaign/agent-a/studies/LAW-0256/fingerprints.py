from pathlib import Path
import numpy as np,hashlib
for f in sorted(Path('.').glob('*.npz')):
 with np.load(f) as a:
  for key in a.files:
   b=a[key]
   print(f,key,'x'.join(map(str,b.shape)) or 'scalar',hashlib.sha256(b.tobytes()).hexdigest())
