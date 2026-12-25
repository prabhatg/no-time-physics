import math,csv
out=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="370" viewBox="0 0 960 370"><rect width="960" height="370" rx="14" fill="#f7f9fa"/>']
ink='#132e41'
teal='#00766b'
red='#af4324'
def line(x,y,u,v,col='#cad5db',w=1):
    out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{w}"/>')
def label(x,y,text,size=14,col=ink,align='start',bold=400):
    out.append(f'<text x="{x}" y="{y}" fill="{col}" font-family="DejaVu Sans,sans-serif" font-size="{size}" text-anchor="{align}" font-weight="{bold}">{text}</text>')
for x,title,desc in [(28,'One rotation, six records','Ideal five-step model at half the transfer time'),(495,'Can one hop time itself?','Rubidium single-atom contrast, fit ± reported error')]:
    label(x,39,title,21,ink,'start',700)
    label(x,66,desc,15)
line(469,23,469,347)
for i in range(5):
    y=275-i*45
    line(74,y,432,y)
    label(66,y+5,f'{i*10}%',14,ink,'end')
for i in range(6):
    p=math.comb(5,i)/32
    x=104+59*i
    out.append(f'<rect x="{x-19}" y="{275-450*p}" width="38" height="{450*p}" rx="3" fill="{teal}"/>')
    label(x,295,i,14,ink,'middle')
    label(x,267-450*p,f'{p*100:.1f}',13,ink,'middle')
label(253,335,'Cursor position in the programmed path',14,ink,'middle')
def X(c):return 585+c*336
for i in range(5):
    c=i/4
    line(X(c),95,X(c),275,red if i==2 else '#cad5db',2 if i==2 else 1)
    label(X(c),295,f'{c:g}',14,red if i==2 else ink,'middle')
for i,r in enumerate(csv.DictReader(open('inputs.csv'))):
    v,e=float(r['contrast']),float(r['fit_error'])
    y=120+i*43
    label(496,y+5,r['panel']+'  /  '+r['side'])
    line(X(v-e),y,X(v+e),y,ink,3)
    for a in [v-e,v+e]:line(X(a),y-6,X(a),y+6,ink,2)
    out.append(f'<circle cx="{X(v)}" cy="{y}" r="4" fill="{teal}"/>')
    label(X(v)+14,y+5,f'{v:.3f}',13)
label(585,330,'Red line marks the fresh-clock ceiling',14,red)
label(585,351,'Kaufman et al. · Table S1, panels 2B and 2C',13)
open('action.svg','w').write('\n'.join(out+['</svg>'])+'\n')
