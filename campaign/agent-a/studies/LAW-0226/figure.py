"""Render a fixed, reproducible slice of the planning grid."""
import csv
rows=[d for d in csv.DictReader(open('grid.csv')) if d['log10a']=='12' and d['a_over_d']=='20' and d['pi_over_chi']=='3' and d['T']=='long']
print('<svg xmlns="http://www.w3.org/2000/svg" width="850" height="474" viewBox="0 0 850 474"><title>Conservative gap between full and half coupling</title><rect width="100%" height="100%" fill="#f6f7f3"/>')
def label(x,y,t,size=16,c='#192c36',bold=400,align='middle'):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-weight="{bold}" font-size="{size}" fill="{c}" text-anchor="{align}">{t}</text>')
label(36,39,'When can the meter separate full and half coupling?',24,bold=700,align='start')
label(36,69,'Lower bound on the full signal minus the rival ceiling and the 95% planning allowance',16,align='start')
label(36,114,'Ratio R',15,bold=700,align='start')
for j,N in enumerate([1,2,4,8,16,64]):
    label(187+j*112,114,str(N)+' packet'+('s' if j else ''),15,bold=700)
for i,R in enumerate([2,4,8,16,64]):
    y=123+i*51
    label(60,y+30,str(R),19,bold=700)
    for j,d in enumerate(rows[6*i:6*i+6]):
        v=float(d['S_lower'])-float(d['cap'])-.07401035936504
        fill='#095e58' if v>0 else '#f4d6be'
        x=133+j*112
        print(f'<rect x="{x}" y="{y}" width="108" height="47" rx="4" fill="{fill}"/>')
        label(x+54,y+30,f'{v:+.3f}',18,'white' if v>0 else '#712d13',700)
label(36,410,'Green cells certify separation in the model. Negative values leave the test undecided.',16,align='start')
label(36,441,'10,000 attempts per radius   ·   η = 0.8   ·   χ = π/3   ·   a = 10¹²   ·   d = a/20   ·   T = 100N/p',15,align='start')
print('</svg>')
