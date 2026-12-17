"""Optional regeneration of reduced spectra from sibling LAW-0270."""
from pathlib import Path
from decimal import Decimal
for tag in ('base640','fine640','fine1600','fine4800'):
    src=Path('../../LAW-0270/waves/'+tag+'.dat')
    data=[line.split() for line in src.read_text().splitlines()[1:]]
    total=sum(Decimal(r)+Decimal(u) for k,u,r,n in data)
    Path(tag+'.bins').write_text('# total '+str(total)+'\n'+''.join(k+' '+r+'\n' for k,u,r,n in data))
