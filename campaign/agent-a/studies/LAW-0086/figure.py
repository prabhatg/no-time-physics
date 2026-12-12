import json
rows=json.load(open('closure-score.json'))['stats']
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 445" role="img">
<title>Charge-dependent phase correction and calibration ambiguity</title>
<rect width="900" height="445" fill="#f7f9fb"/>
<g font-family="sans-serif" fill="#162d40">
<text x="28" y="39" font-weight="bold" font-size="23">Can local contacts calibrate the receiver?</text>
<text x="28" y="70" font-size="16">24 synthetic readings per cell · absolute error limit 0.01</text>""")
for j,label in enumerate(['Uncorrected','One charge','Matched charge']):
    print(f'<text x="{340+210*j}" y="111" text-anchor="middle" font-size="17">{label}</text>')
for i,(key,title) in enumerate(zip(['clear','reversed','recoil','disturbed','twin'],['Unshifted','Reversed phase','Charge dependent','Order disturbance','Both phases reversed'])):
    y=128+48*i
    print(f'<text x="28" y="{y+25}" font-size="16">{title}</text>')
    for j,(a,u) in enumerate(zip(rows[key]['accepted'],rows[key]['unsafe'])):
        x=250+210*j
        for v,c in zip([a-u,u,24-a],['#126457','#ae3b25','#ced8e1']):
            if v:
                print(f'<rect x="{x}" y="{y}" width="{v*7.5}" height="36" fill="{c}"/>')
                print(f'<text x="{x+v*3.75}" y="{y+24}" font-size="15" text-anchor="middle" fill="{"white" if c!="#ced8e1" else "#162d40"}">{v}</text>')
                x+=v*7.5
for j,(label,c) in enumerate(zip(['Within limit','Above limit','Refused'],['#126457','#ae3b25','#ced8e1'])):
    x=180+j*210
    print(f'<rect x="{x}" y="393" width="18" height="18" fill="{c}"/><text x="{x+27}" y="408" font-size="16">{label}</text>')
print('</g></svg>')
