import json
from medium import setup,ringdown,static_charge
d=json.load(open('design.json'))
m=setup();cal={}
for label in d['route_labels']:
    b=m['sound'][label];w2=m['n0']
    t,_,_,_=ringdown(0.,w2,b,'field',2e-12)
    rz=d['stamp_resolution'];ry=d['charge_resolution']
    y=static_charge(d['screen_calibration_k'],w2,b)
    cal[label]={'first_uniform_field_zero':round(round(t/rz)*rz,6),
                'low_k_induced_charge_fraction':round(round(y/ry)*ry,7)}
with open('calibration.json','w') as f:json.dump(cal,f,indent=2);f.write('\n')
