"""Run as python compatibility.py ../LAW-0271/response. No archive edits."""
from pathlib import Path
import sys,subprocess
def clean(t):
    out=[]
    for i,line in enumerate(t.splitlines()):
        words=line.split()
        if i<16 and words[0]=='fine1600k0' and len(words)==12:
            words[7]='%.6g'%float(words[7])
        if words[0] in ['vac0k0','vac0k3']:
            words[1:]=['0' if abs(float(x))<1e-12 else x for x in words[1:]]
        out.append(' '.join(words))
    return out
if len(sys.argv)>1:
    path=Path(sys.argv[1])
    expected=(path/'stats.log').read_text()
    actual=subprocess.check_output([sys.executable,'stats.py'],cwd=path,text=True)
    assert clean(expected)==clean(actual)
    assert clean(expected)!=clean(expected.replace('0.07811973','0.07813000'))
    assert clean(expected)==clean(expected.replace('0.07811973','0.078119729'))
    print('LAW-0271 response replay passed with narrow rounding correction')
