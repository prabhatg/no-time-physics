"""Blind to the frozen forecasts while transporting the angular-time records."""
import csv
import json
import math
from pathlib import Path

def acquire(D,case,n):
    f=case['fraction']; total=D['source_comoving_marks']; ds=total*f; ls=total-ds
    direct=math.exp(-case['depth'])
    surviving={'absorb':0.,'scatter':1.,'mixed':.5}[case['screen']]
    moved=(1-direct)*surviving
    rows=[]
    sums=[direct,0.,0.,0.,0.]
    for i in range(n):
        r=ds*D['theta_radians']*math.sqrt(1+3*(i+.5)/n)
        # Stable excess length over the direct ray, without paraxial expansion.
        length=r*r/(math.hypot(ds,r)+ds)+r*r/(math.hypot(ls,r)+ls)
        t=length/D['c_marks_per_tick']*1e6
        angle=math.atan2(r,ds)
        w=moved/n
        inner=angle<math.atan(math.sqrt(2.5)*D['theta_radians'])
        rows.append([case['id'],i,format(angle,'.11g'),format(t,'.11g'),format(w,'.12g')])
        sums[1]+=w
        if t<=3:sums[2]+=w
        if not inner and t>9:sums[3]+=w
        if inner:sums[4]+=w
    assert abs(direct + sums[1] + (1-direct)*(1-surviving)-1)<1e-12
    return sums,rows,(1-direct)*(1-surviving)

def main():
    D=json.loads(Path('design.json').read_text());pred=json.loads(Path('forecast.json').read_text());results=[];rays=[]
    for case,p in zip(D['cases'],pred,strict=True):
        ys,rows,lost=acquire(D,case,D['radial_strata'][1])
        coarse,_,_=acquire(D,case,D['radial_strata'][0])
        delta=max(abs(s-t) for s,t in zip(ys,coarse)); assert delta<D['probability_tolerance']
        rays+=rows
        result={'case':case['id'],'role':case['role'],'readings':ys,'coarse':coarse,'max_refinement':delta,'direct_delay_microticks':0.,'absorbed_per_issue':lost,
            'first_last_detected_halo_microticks':[float(rows[0][3]),float(rows[-1][3])] if ys[1] else [],
            'channels':D['channels']}
        for m in ('absorb','scatter'):
            result[m+'_residuals']=[a-b for a,b in zip(ys,p[m])]
            result[m+'_pass']=all(abs(v)<=D['probability_tolerance'] for v in result[m+'_residuals'])
        results.append(result)
    with open('rays.csv','w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['case','radial_stratum','sky_radians','delay_microticks','received_fluence']);writer.writerows(rays)
    Path('readings.json').write_text(json.dumps(results,indent=2)+'\n')
    return results
if __name__=='__main__': main()
