from common import *
from instruments import Apparatus,TRUE_K
from ledger import make_events,selected
def scope(kind,d):
 return {key:z for key,z in d.items() if ((kind=='G216' and key.startswith(('rod/','radar/'))) or (kind=='T154' and key.startswith('frequency/')) or (kind=='G217' and not key.startswith(('frequency/','rod/','radar/'))))}
def main():
 kind=Path('experiment.txt').read_text().strip()
 obs=[];paths=[];books=[];checks=[]
 for layout,s in CASES.items():
  instrument=Apparatus(s,TRUE_K);instrument.prepare()
  off=Apparatus(s,0.);off.prepare()
  for name,fixture in [('on',instrument),('zero',off)]:
   fields=scope(kind,fixture.measure()) if kind in ('G216','G217','T154') else {}
   if kind.startswith('T'):
    branches=make_events(s,fixture.carrier)
    stats,raw,ledger=selected(kind,branches,'matched');fields.update(stats)
    for r in raw:paths.append(dict(layout=layout,fixture=name,**r))
    books.append(dict(layout=layout,fixture=name,**ledger))
    checks.append(dict(layout=layout,test=name+'/launch_balance',residual=abs(ledger['captures']+ledger['no_capture_launches']-1),bound=1e-11))
    checks.append(dict(layout=layout,test=name+'/work_balance',residual=abs(ledger['work_closure']),bound=1e-15))
   for key,z in fields.items():
    z=complex(z);obs.append(dict(layout=layout,fixture=name,obs=key,real=z.real,imag=z.imag))
   if name=='zero' and not kind.startswith('T'):
    checks.append(dict(layout=layout,test='zero_release_response',residual=max(abs(x) for x in fields.values()),bound=1e-9))
  pulse_integral=quad(lambda u:instrument.dm*instrument.norm(u),0,s['D'],points=[.36*s['D'],.55*s['D']])[0]
  checks.append(dict(layout=layout,test='null_flux_integral',residual=abs(pulse_integral-instrument.dm),bound=1e-10))
 write('instrument.csv',obs);write('checks.csv',[dict(r,passed=int(r['residual']<r['bound'])) for r in checks])
 if paths:write('branches.csv',paths);write('detector.csv',books)
if __name__=='__main__':main()
