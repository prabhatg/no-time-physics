"""Frozen instrument. Its only inputs are public calibrations, channel readings and the meter boundary."""
from fractions import Fraction

def transfer(mx,fx,mh,fh,mk,fk):
    if any(v=='' for v in (mx,fx,mh,fh,mk,fk)):return None
    return Fraction(180000-12*(fx-mx)-15*(fh-mh)-(fk-mk),20)

def compatible(readings,calibrations,boundary,view):
    # Scan every allowed integral calibration zero. No setting labels or queried truth.
    keys=[k for k,v in readings.items() if v!='' and k!='id' and
          (view!='endpoint' or k.startswith('f')) and (view=='full' or not k.endswith('k'))]
    ans=set()
    for t in calibrations:
        if t['boundary']!=boundary:continue
        for z in range(-30,31):
            if all(readings[k]==int(t[k])+(z if k.endswith('k') else 0) for k in keys):
                ans.add(t['hypothesis'])
                break
    return '|'.join(sorted(ans)) or 'NONE'
