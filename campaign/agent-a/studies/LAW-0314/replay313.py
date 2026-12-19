"""Optional portability check against the existing 313 checkout. No parent file changes."""
from pathlib import Path
import sys
base=Path(sys.argv[1]).resolve()
before=(base/'gates.py').read_text()
src=Path('gates.py').read_text().split('# Regression')[0].replace("Path('smt',","Path(base,'smt',")
src+=before[before.index("a,b,c,d,k,p,q,r,s,t,u,v,w,x,y,z=Reals"):]
assert '--write' not in sys.argv
exec(compile(src,'replayed313','exec'))
