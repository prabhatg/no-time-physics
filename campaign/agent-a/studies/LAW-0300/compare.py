"""Tolerant display check only for the named numerical logs."""
from decimal import Decimal
import re,sys,math
from pathlib import Path
name=sys.argv[1]
assert name in ('cone','alpha','response','window','edge','extended','calibration','joint')
old=Path(name+'.log').read_text()
new=sys.stdin.read()
number=r'(?<![a-zA-Z0-9_])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
def match(x,y):
    if re.sub(number,'#',x)!=re.sub(number,'#',y):return False
    for m,b in zip(re.finditer(number,x),re.findall(number,y),strict=True):
        a=m.group()
        if a==b:continue
        if re.fullmatch(r'[+-]?\d+',a):return False
        se=re.match(r" se ("+number+")",x[m.end():])
        if name in ('alpha','joint') and se and abs(Decimal(b)-Decimal(a)) <= min(Decimal(1).scaleb(Decimal(a).as_tuple().exponent), Decimal(se[1])):continue
        if name in ('edge','extended') and abs(float(a)-float(b))<=2e-6:continue
        if not math.isclose(float(a),float(b),rel_tol=0 if name in ('edge','extended') else 2e-5,abs_tol=1e-12):return False
    return True
assert match(old,new),name+' exceeded tolerance'
if name=='cone':
    assert '0.0875515' in old
    assert match(old,old.replace('0.0875515','0.0875514'))
    assert not match(old,old.replace('0.0875515','0.0875615'))
    assert not match(old,old.replace('65536','65535'))
if name=='alpha':
    assert 'a=8.3776 1.4977e-06 se 5.5e-10' in old
    assert match(old,old.replace('1.4977e-06','1.4978e-06'))
    assert not match(old,old.replace('1.4977e-06','1.4979e-06'))
