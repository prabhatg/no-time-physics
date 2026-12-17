from pathlib import Path
import re
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="490" viewBox="0 0 1000 490"><rect width="1000" height="490" fill="#fafafa"/>']
ink='#142942';teal='#006d69';red='#ac4428'
def label(x,y,s,size=17,c=ink,b=400,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c=ink,w=1):
    out.append(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{c}" stroke-width="{w}"/>')
label(38,44,'A gauge match with seven new color flavors',29,ink,700)
label(38,76,'D and both Q masses fixed at 45 TeV. Both U masses vary together. L stays at 1.1 TeV.',18)
label(38,125,'01    Inverse coupling gap at the crossing',18,ink,700)
label(535,125,'02    Condensate energy near the origin',18,ink,700)
def X(u):return 90+(u-150)*1.08
def Y(y):return 270-y*310
out.append('<rect x="90" y="192.5" width="378" height="155" fill="#d6eee7"/>')
for y in [-.25,0,.25]:
    line(90,Y(y),468,Y(y),'#94acb4')
    label(81,Y(y)+5,str(y),15,ink,400,'end')
label(101,216,'Accepted band',15,teal)
for r in Path('window.log').read_text().splitlines():
    if not r.startswith('U scaleEst'):continue
    u=float(r.split()[5])/1000
    j=float(re.findall(r'\[([-.0-9]+) ',r)[0])
    assert abs(j)<.5
    label(X(u),406,f'{u:g}',15,ink,400,'middle')
    col=teal if abs(j)<.25 else red
    out.append(f'<circle cx="{X(u)}" cy="{Y(j)}" r="6" fill="{col}"/>')
    if u==300:label(X(u),Y(j)-15,'+.00456',16,teal,700,'middle')
label(278,436,'U mass (TeV)',16,ink,400,'middle')
line(555,272,957,272,'#94acb4')
line(756,154,756,385,'#94acb4')
line(566,167,756,272,red,3)
line(566,347,756,272,teal,4)
line(756,272,946,377,teal,4)
label(549,158,'Frozen orientation',15,red)
label(558,375,'Aligned trial',16,teal,700)
label(845,304,'Aligned',16,teal,700)
label(556,260,'−X',16)
label(927,260,'+X',16)
label(765,260,'0',16)
label(749,417,'Negative side shown at the 5/7 bound.',16,ink,400,'middle')
label(749,439,'Equilibrium energy can lie lower.',16,ink,400,'middle')
label(38,474,'LAW-0264     Two-loop threshold model and a conditional chiral limit. No measured data points.',15)
Path('flavors.svg').write_text(''.join(out)+'</svg>\n')
