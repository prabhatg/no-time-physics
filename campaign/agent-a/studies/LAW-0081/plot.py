import json
def data(file):return json.load(open(file))
sets=[data('score.json')['metrics']['split'][1:],data('joint-score.json')['metrics']['split'][1:]]
q=data('challenge.json')
s=[abs(complex(*u['B'])-complex(*v['B'])) for u,v in zip(q[0][:4],q[1][:4])]
sets.append([min(s),max(s)])
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="320" viewBox="0 0 900 320"><title>Range of double-clock separation in matched pairs</title><rect width="900" height="320" fill="#f4f7f9"/><g font-family="sans-serif" fill="#152e42">')
def text(x,y,label,size=15):print(f'<text x="{x}" y="{y}" font-size="{size}">{label}</text>')
text(25,37,'How far apart can the double clocks read?',24)
text(25,65,'Observed complex distance between signs for each set of matched records. Dimensionless.')
for n in range(7):
    x=310+70*n
    print(f'<path d="M{x} 91v158" stroke="#c4d0d8"/>')
    text(x-10,270,f'{n/5:.1f}',13)
for n,(lo,hi) in enumerate(sets):
    y=116+n*54
    text(25,y+5,['Site readings and converter','Plus mean energy and flag','Plus energy–flag coincidences'][n])
    print(f'<path d="M{310+350*lo:.3f} {y}H{310+350*hi:.3f}" stroke="#117872" stroke-width="12" stroke-linecap="round"/>')
    text(755,y+5,f'{lo:.3f}–{hi:.3f}')
text(25,302,'LAW-0081   /   Three distinct device families, 24, 12 and 4 matched pairs respectively',14)
print('</g></svg>')
