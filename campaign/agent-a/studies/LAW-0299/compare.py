"""Tolerant display check only for the named numerical cosmology logs."""
import re,sys,math
from pathlib import Path
name=sys.argv[1]
assert name in ('cone','alpha','response')
old=Path(name+'.log').read_text()
new=sys.stdin.read()
number=r'(?<![a-zA-Z0-9_])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
def match(x,y):
    if re.sub(number,'#',x)!=re.sub(number,'#',y):return False
    for a,b in zip(re.findall(number,x),re.findall(number,y),strict=True):
        if a==b:continue
        if re.fullmatch(r'[+-]?\d+',a):return False
        if not math.isclose(float(a),float(b),rel_tol=2e-5,abs_tol=1e-12):return False
    return True
assert match(old,new),name+' exceeded tolerance'
if name=='cone':
    assert '0.0875515' in old
    assert match(old,old.replace('0.0875515','0.0875514'))
    assert not match(old,old.replace('0.0875515','0.0875615'))
    assert not match(old,old.replace('65536','65535'))
