import csv,json,math
from pathlib import Path
from medium import setup,ringdown,static_charge

def write(name,rows):
    with open(name,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');wr.writeheader()
        for row in rows:
            wr.writerow({k:(format(v,'.12g') if isinstance(v,float) else v) for k,v in row.items()})

d=json.load(open('design.json'));m=setup();w2=m['n0'];rows=[];trace=[];outputs={}
for label in d['route_labels']:
    b=m['sound'][label]
    for k in d['held_k']:
        for mode in ('density','transverse','screen'):
            t=0.;dg=gauss=change=0.
            if mode=='screen':val=static_charge(k,w2,b)
            else:
                t,dg,gauss,seq=ringdown(k,w2,b,mode,2e-12)
                coarse,_,_,_=ringdown(k,w2,b,mode,2e-9)
                val=math.pi/(2*t);change=abs(val-math.pi/(2*coarse))
                for stamp,(e,j,x) in seq:
                    trace.append(dict(label=label,k=k,detector=mode,time=stamp,field=e,current=j,density_or_B=x))
            outputs[label,k,mode]=val
            exact={'density':math.hypot(math.sqrt(w2),b*k),'transverse':math.hypot(math.sqrt(w2),k),'screen':w2/(w2+b*b*k*k)}[mode]
            err=abs(val-exact)
            assert err<3e-10 and dg<2e-9 and gauss<1e-11 and change<3e-8
            rows.append(dict(label=label,k=k,detector=mode,reading=val,first_zero=t if mode!='screen' else '',
                analytic_crosscheck=exact,abs_check=err,rel_energy_drift=dg,abs_Gauss_drift=gauss,refinement_change=change))
write('observations.csv',rows);write('traces.csv',trace)
scores=[]
for r in csv.DictReader(open('forecast.csv')):
    v=outputs[r['label'],float(r['k']),r['detector']];p=float(r['prediction'])
    scores.append(dict(**r,observation=v,abs_error=abs(v-p),passed=int(abs(v-p)<=d['tolerance'])))
write('scores.csv',scores)
# Numeric separation bound for either common uniform-only forecast.
bound=[dict(k=k,detector=mode,half_separation=abs(outputs['sample-A',k,mode]-outputs['sample-B',k,mode])/2)
       for k in d['held_k'] for mode in ('density','transverse','screen')]
write('bounds.csv',bound)
h=250
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 250" role="img"><title>Uniform calibration and held electron-fluid modes</title><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#193647"><text x="12" y="24" font-size="16">Half the separation between two equally calibrated media</text><text x="12" y="44" font-size="12">Density and transverse: angular frequency. Screening: induced charge fraction.</text>']
for i,row in enumerate(bound):
    x=27+(i//3)*199;y=70+(i%3)*45;v=row['half_separation']
    svg.append(f'<text x="{x}" y="{y}" font-size="12">k={row["k"]:.0f} {row["detector"]}: {v:.4f}</text><rect x="{x}" y="{y+4}" width="{v*600:.4f}" height="10" fill="#146f82"/>')
svg.append('<text x="12" y="220" font-size="12">Every nonzero separation constrains an observer given only the uniform field ringdown.</text></g></svg>')
Path('figure.svg').write_text(''.join(svg)+'\n')
