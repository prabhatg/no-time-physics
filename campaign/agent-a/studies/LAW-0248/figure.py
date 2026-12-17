import numpy as np
x,q,l,b,Y,V,N,T,S=np.loadtxt('path.csv',delimiter=',').T
print('''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="566" viewBox="0 0 960 566" font-family="DejaVu Sans,sans-serif" fill="#172F40">
<rect width="960" height="566" fill="#f7fafa"/>
<text x="40" y="43" font-size="25" font-weight="bold">The bath passes 170 GeV twice</text>
<text x="40" y="71" font-size="15">Local hilltop test   /   5 meV gravity scalar   /   first end of acceleration at mt = 433.2</text>''')
def X(x):return 100+(x-390)*4
def label(a,b,t,anchor='middle',color='#172F40',size=14):
    print(f'<text x="{a}" y="{b}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{t}</text>')
def line(a,b,c,d,color='#D7E2E6',style=''):
    print(f'<path d="M{a} {b}L{c} {d}" stroke="{color}" {style}/>')
for y0,span,unit,arr,col,marks in [(290,300,'Bath temperature (GeV)',T,'#106879',[0,100,170,200,300]),(490,1,'Comoving entropy / final value',S,'#B34529',[0,.25,.5,.75,1])]:
    def y(v):return y0-155*v/span
    label(100,y0-171,unit,'start',col,16)
    for m in marks:
        line(100,y(m),900,y(m),'#96A8B0' if m==170 else '#D7E2E6')
        label(88,y(m)+5,m,'end')
    for v in [431.1296,487.6768]:
        line(X(v),y0,X(v),y(span),'#536874','stroke-dasharray="5 4"')
    pts=' '.join(f'{X(a):.2f},{y(b):.2f}' for a,b in zip(x,arr) if 390<=a<=590)
    print(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.2"/>')
label(315,128,'266 GeV',color='#106879')
label(252,196,'heating','end')
label(513,196,'cooling','start')
label(223,471,'1.79%')
label(480,387,'86.56%','end')
for a in range(390,591,25):label(X(a),517,a)
label(500,547,'Jordan proper time in units of the inverse scalar mass (mt)')
print('</svg>')
