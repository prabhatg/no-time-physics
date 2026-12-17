import csv
def lab(x,y,s,z=16,c='#24334b',a='start',w=400):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s}</text>')
def bar(x,y,w,h,c):
    print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="3"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" width="910" height="490" viewBox="0 0 910 490"><title>Exterior readout under unknown internal routing</title>')
bar(0,0,910,490,'#f7f8f6')
lab(30,37,'Can an exterior probe distinguish the two couplings?',24,w=700)
lab(30,66,'Predicted signed reading with the same total energy on the opposing sheet',16)
bar(32,93,22,14,'#ba592b')
lab(63,106,'Half coupling, allowed up to the bar end')
bar(470,93,22,14,'#106c70')
lab(501,106,'Full coupling, allowed from the bar start')
for i in range(6):
    lab(166+134*i,145,f'{i/5:.1f}',15,a='middle')
for i,r in enumerate(t for t in csv.DictReader(open('outer.csv')) if t['L']=='16' and t['h']=='.001'):
    l=max(0,float(r['full_floor']))
    h=min(1,float(r['half_ceiling']))
    y=165+i*50
    lab(33,y+17,r['n']+' packet'+('s' if i else ''),16)
    bar(166,y,670,24,'#e3e8eb')
    bar(166,y,round(670*h,2),11,'#ba592b')
    bar(round(166+670*l,2),y+13,round(670*(1-l),2),11,'#106c70')
    if l>h:
        lab(166+335*(h+l),y+18,f'{l-h:.3f} gap',15,a='middle',w=700)
lab(31,437,'At least four packets suffice in this slice. The 95% planning allowance is 0.0741.',16,w=700)
lab(31,466,'Bank radius 16a   ·   spread ±0.1%   ·   10,000 attempts   ·   80% independent efficiency',15)
print('</svg>')
