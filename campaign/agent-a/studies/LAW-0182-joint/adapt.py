"""Specialize published Wilson routines with a spatial coefficient, retaining the same time convention."""
import wilson
from pathlib import Path
src=Path(wilson.__file__).read_text()
for old,new in [('def matrix(A,W,angle=None)','def matrix(A,W,angle=None,eta=1.)'),
 ('v[:,None]*P[u,w]','(eta if i<3 else 1.)*v[:,None]*P[u,w]'),
 ('def invert(A,W,m=.1,angle=None)','def invert(A,W,m=.1,angle=None,eta=1.)'),
 ('H=matrix(A,W,angle)','H=matrix(A,W,angle,eta)'),
 ('M=(4+m)','M=(1+3*eta+m)')]:
    assert src.count(old)==1
    src=src.replace(old,new)
print(src)
