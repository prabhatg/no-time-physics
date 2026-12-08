"""Compare the independently reconstructed source/atom response and audit the historical recoil arithmetic."""
import argparse,json,math
from pathlib import Path
from residence import read,write

def main():
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path);a=p.parse_args();out=[]
    maps={'T180':{'total_dwell':'elapsed','mechanical_x':'mechanical_x','mechanical_y':'mechanical_y','spin_x':'spin_x','spin_y':'spin_y','gap_action':'gap_action'},
          'T181':{'phase0':'phase0','phase_minus':'phase-1','phase_plus':'phase1'},
          'G243':{'servo_work':'servo_work','mount_heat':'mount_heat'},
          'G244':{x:x for x in ('reflected','primary_return','thermal_return','spill','heat_exported','stored_gap','stored_heat')}}
    for e,fields in maps.items():
        obs={(r['case'],r['boundary'],r['observable']):float(r['value']) for r in read(a.experiments/e/'observations.csv')}
        for r in read(a.output/'material-forecast.csv'):
            for k,t in fields.items():
                x=float(r[k]);tar=obs[r['case'],r['boundary'],t];d=abs(x-tar)
                out.append(dict(experiment=e,case=r['case'],boundary=r['boundary'],observable=t,
                           independent=x,held=tar,error=d,passed=int(d<.01)))
    write(a.output/'material-checks.csv',out)
    d=a.experiments/'G245';cal=json.loads((d/'cal-input.json').read_text());held=json.loads((d/'published.json').read_text())
    target=cal['cs_recoil']*cal['ArCs']/cal['Arn'];se=target*sum(cal[s]/cal[k] for s,k in [('cs_recoil_sd','cs_recoil'),('s_ArCs','ArCs'),('s_Arn','Arn')])
    hm=held['neutron_h_over_m'];rho=hm/target;nr=held['sigma_neutron_h_over_m']
    sig=rho*(nr/hm+se/target)
    eta=(held['neutron_effective_g']/cal['local_g'])*math.sqrt(rho)
    ferr=eta*(held['sigma_neutron_effective_g']/held['neutron_effective_g']+cal['local_g_sd']/cal['local_g']+.5*sig/rho)
    old=read(d/'ratio-bounds.csv')
    out=[]
    for r,v,sd in zip(old,(rho,eta),(sig,ferr)):
        assert abs(v-float(r['estimate']))<1e-11 and abs(sd-float(r['adverse_sigma']))<2e-12
        out.append(dict(quantity=r['quantity'],value=v,adverse_sigma=sd,pull_from_unity=(v-1)/sd,
                        lower=v-1.96*sd,upper=v+1.96*sd))
    write(a.output/'empirical-checks.csv',out)
if __name__=='__main__':main()
