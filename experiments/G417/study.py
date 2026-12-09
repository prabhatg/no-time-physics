"""Retrospective consistency check on published reconstructed amplitudes."""
from suiteio import *
from math import hypot,sin,sqrt
def forecast():
    writecsv('forecast.csv',['case','candidate','competitor'],[('RENO',.0851,sin(2*.28)**2)])
def score():
    a,b=read_forecasts()['RENO']
    target=.0896; stat=.0048; syst=.0047; calibr=.0024
    sig=hypot(stat,syst)
    combined=hypot(sig,calibr)
    z=(a-target)/combined
    zalt=(b-target)/sig
    writecsv('paths.csv',['experiment','observable','value','unc_stat','unc_syst','unc_total','source'],
      [('Daya Bay','sin2_2theta13',a,'','',calibr,'10.1103/PhysRevLett.130.161802'),('RENO','sin2_2theta13',target,stat,syst,sig,'10.1103/PhysRevLett.121.201801')])
    writecsv('scores.csv',['rule','forecast','measurement','forecast_minus_measurement','sigma','pull','passes_2sigma'],[('Daya Bay transfer',a,target,a-target,combined,z,abs(z)<=2),('B114 literal mixing angle',b,target,b-target,sig,zalt,abs(zalt)<=2)])
    r=dict(z=z,z_literal=zalt,combined_sigma=combined,measurement_sigma=sig,nominal=a,literal=b,measurement=target)
    Path('metrics.json').write_text(json.dumps(r,indent=2)+'\n')
    def x(v): return 65+v/.33*495
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="210"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="14" fill="#16334d"><text x="12" y="22">Reactor disappearance amplitude with one-standard-error intervals</text>']
    for i,(name,mu,err) in enumerate([('RENO',target,sig),('Daya Bay',a,calibr),('B114 toy',b,0)]):
        y=55+42*i
        parts.append(f'<text x="12" y="{y}">{name}</text><path d="M{x(mu-err):.3f} {y} H{x(mu+err):.3f}" stroke="#407868" stroke-width="4"/><circle cx="{x(mu):.3f}" cy="{y}" r="4" fill="#142f4a"/>')
    parts.append('<text x="65" y="185">0</text><text x="230" y="185">sin²(2θ₁₃), dimensionless</text><text x="545" y="185">0.33</text></g></svg>')
    Path('figure.svg').write_text('\n'.join(parts)+'\n')
if __name__=='__main__': {'forecast':forecast,'score':score}[sys.argv[1]]()
