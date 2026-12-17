"""Compare the same physical volume at fixed clocks. Read an archived or fresh stream."""
from pathlib import Path
import sys
rows={}
for line in Path(sys.argv[1]).read_text().splitlines():
    p=line.split()
    if p[1]=="seed":continue
    if p[1]=="offset": keys=p[1:]; continue
    if p[0]=='run':
        N=int(p[2]); ref=float(p[6]); assert p[1]=='21' and p[8]=='122'
    else:
        a=dict(zip(keys,map(float,p[1:]),strict=True))
        rows[(N,ref,a['offset'])]=a
        assert a['workResidual']<1e-9 and a['chargeResidual']<1e-12
        assert abs(a['logComovingEntropyRatio'])<1e-11
        if N==10:assert a['winds']==a['common10Winds']
for t in [121,201,241,257]:
    print('offset',t)
    for name in ['lineDensity','maxRayArea','minRayArea','coherentSquare','meanSinSquare','common10Winds']:
        values=[rows[N,.29,t][name] for N in [10,14,16,18,20]]
        gaps=[abs(x/y-1) for x,y in zip(values,values[1:])]
        stable=gaps[-1]<=.1 and gaps[-2]<=.1
        dt=abs(values[0]/rows[10,.45,t][name]-1)
        print(name,'values',*('%g'%x for x in values),'fractional_changes',*('%.5g'%x for x in gaps),'plateau',stable,'temporal10','%.5g'%dt)
for name in ['workResidual','chargeResidual','logComovingEntropyRatio','bathFraction']:
    print('range',name,*('%g'%op(r[name] for r in rows.values()) for op in (min,max)))
