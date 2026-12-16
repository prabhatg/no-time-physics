from pathlib import Path
import math,re,subprocess,sys
pattern=r'(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?'
def compare(a,b):
    # Keep + and - outside the magnitude, including the sign inside complex arrays.
    assert re.sub(pattern,'_',a).split()==re.sub(pattern,'_',b).split()
    for s,t in zip(re.findall(pattern,a),re.findall(pattern,b),strict=True):
        if s.isdigit():assert s==t
        else:assert math.isclose(float(s),float(t),abs_tol=1e-8,rel_tol=1e-6),(s,t)
a=Path('echo.log').read_text()
b=subprocess.check_output([sys.executable,'echo.py'],text=True)
compare(a,b)
compare('model 1.000000001 1e-16','model 1.000000002 1e-32')
for c in ['model 1.01','other 1.0']:
    try:compare('model 1.0',c)
    except AssertionError:continue
    raise RuntimeError('negative control')
print('Verified LAW-0232 echo solutions to absolute 1e-8 or relative 1e-6')
