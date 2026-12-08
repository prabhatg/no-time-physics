"""Operates only on the declared reference readings and public instrument design."""
import csv,json,math
d=json.load(open('design.json'));cal=json.load(open('calibration.json'))
with open('forecast.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(('label','model','omega_plasma','beta','k','detector','prediction'))
    for label,data in cal.items():
        omega=math.pi/(2*data['first_uniform_field_zero'])
        frac=data['low_k_induced_charge_fraction']
        beta=omega*math.sqrt(1/frac-1)/d['screen_calibration_k']
        for model,speed in [('uniform_soft',d['soft_slope']),('uniform_stiff',d['stiff_slope']),('uniform_plus_screen',beta)]:
            for k in d['held_k']:
                wl=math.hypot(omega,speed*k)
                for mode,forecast in [('density',wl),('transverse',math.hypot(omega,d['c']*k)),('screen',omega**2/wl**2)]:
                    w.writerow((label,model,f'{omega:.12g}',f'{speed:.12g}',k,mode,f'{forecast:.12g}'))
