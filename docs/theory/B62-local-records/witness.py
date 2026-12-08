import csv
from short import calibration
from instrument import observations
rows=list(csv.DictReader(open('pilots.csv')))
fields=('rotor','spin_transverse','spin_longitudinal','atom')
pulses=[(.20,'stored',.75),(.50,'heat',.5),(.9,'stored',-.75),(1.42,'heat',-.5),(1.50,'stored',1.)]
with open('witness.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['link','rule','instrument','real','imag','error_vs_physical'])
    for link,h in [('A',.23),('B',.38)]:
        held=observations(pulses,0.,h-.15,held=True)
        for arm in ('reciprocal','paired'):
            d=calibration(link,arm)
            # Arbitrary shift of all receiver stamps has no effect on either forecast.
            shifted=[{**r,'receiver_stamp':str(float(r['receiver_stamp'])+13.625)} for r in rows]
            assert abs(d-calibration(link,arm,shifted))<1e-12
            for field,a,b in zip(fields,observations(pulses,0.,d),held):
                w.writerow([link,arm,field,format(a.real,'.12g'),format(a.imag,'.12g'),format(abs(a-b),'.12g')])
