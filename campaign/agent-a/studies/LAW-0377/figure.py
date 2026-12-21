from pathlib import Path
import re
s=Path('bench.log').read_text().splitlines()
def row(key):
    return [float(x) for x in re.findall(r'\[([-.0-9]+) ',next(l for l in s if l.startswith(key)))]
a=row("h, predicted")
b=row("alternate shift")
values=[a[2],a[4],b[0]]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="325" viewBox="0 0 860 325" role="img" aria-labelledby="title desc">',
'<title id="title">Predicted change in second trap force</title><desc id="desc">The equilibrium and active models have the same passive distribution and predict opposite signs.</desc>',
'<rect width="860" height="325" rx="10" fill="#f6f8fa"/>',
'<g font-family="DejaVu Sans, sans-serif" fill="#142e42">']
def label(x,y,t,size=15,anchor='start',w=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{t}</text>')
label(25,36,'Does the second trap pull in the same direction?',23,w=700)
label(25,65,'Proposed drive on bead 1 of +88.62 fN   /   Change in the force reading on bead 2, in fN')
for i in range(-15,21,5):
    x=460+14*i
    svg.append(f'<path d="M{x} 88V258" stroke="{("#7890a1" if i==0 else "#d5dfe5")}"/>')
    label(x,280,str(i),13,'middle')
for j,(t,v,c) in enumerate(zip(['Equilibrium','Linear estimate','Active feedback'],values,['#00796c','#809aa9','#b64924'])):
    y=116+54*j
    label(25,y+5,t,16)
    x=460+14*v
    svg.append(f'<rect x="{min(460,x):.2f}" y="{y-14}" width="{14*abs(v):.2f}" height="28" fill="{c}"/>')
    label(round(x+(10 if v>0 else -10)),y+5,f'{v:+.2f}',15,'start' if v>0 else 'end',700)
label(25,309,'Model forecasts only. The equilibrium and active cases share the same unforced position statistics.',14)
svg.append('</g></svg>')
Path("results.svg").write_text('\n'.join(svg)+'\n')
