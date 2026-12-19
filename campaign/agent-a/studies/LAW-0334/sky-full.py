"""Post-score optional unbinned check, needs the original STAT+SYS file."""
from pathlib import Path
import numpy as np,sys,hashlib
from sky import survey
cov=Path(sys.argv[1])
assert hashlib.sha256(cov.read_bytes()).hexdigest()=='abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc'
C=np.loadtxt(cov,skiprows=1).reshape(1701,1701)
sel=np.loadtxt('sky-selected.dat',dtype=int)
survey('plus',600,True,full=C[sel][:,sel])
