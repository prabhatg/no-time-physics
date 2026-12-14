"""Verify all per-history flags, summarize in exact integer counts, preserve lossless bits."""
import os,base64,hashlib,zlib
import numpy as np
from pathlib import Path
for log in ['score','refine']:
 data=[]
 for line in Path(log+'.log').read_text().splitlines():
  if not line[0].isdigit():continue
  m,a,r,base,*tail=line.split()
  f=Path(os.environ['LAW_RAW'])/f'{m}-{a}-{r}.npz'
  with np.load(f) as y:
   bits=y['decisions'];s=y['scores']
   assert list(np.unpackbits(bits,axis=1).sum(axis=1))==list(map(int,tail[:-1]))
   assert hashlib.sha256(bits.tobytes()).hexdigest()==tail[-1]
   assert min(abs(s-float(base)))>0.00000051
   assert np.array_equal(np.unpackbits(bits[2]),s<=float(base))
   assert np.all(y['mid'][np.unpackbits(bits[8]).astype(bool)]>y['early'][np.unpackbits(bits[8]).astype(bool)])
   data.append(bits.tobytes())
 raw=b''.join(data)
 b=Path(log+'.b64')
 if b.exists():
  assert zlib.decompress(base64.b64decode(b.read_bytes()))==raw
 else:b.write_bytes(base64.encodebytes(zlib.compress(raw,9)))
 print(log,len(data),len(raw),hashlib.sha256(raw).hexdigest())
