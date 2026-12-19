from math import log10
def rows(name):
    return [s.split() for s in open(name+'.log')]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 384" role="img"><title>No finite-window breaking and the cost of point noise</title><rect width="940" height="384" fill="#fafbf7"/><g fill="#173344" font-family="sans-serif">')
blue='#14628a';red='#bb4520'
def label(x,y,s,n=14,c='#173344',w=400):
    print(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{n}" fill="{c}" font-weight="{w}">{s}</text>')
def line(x,y,u,v,c='#d0dde3',w=1):
    print(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" stroke="{c}" stroke-width="{w}" />')
def dot(x,y,c):
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{c}"/>')
label(26,33,'Conditioned triplet loop slope',20,w=700)
label(26,57,'Density 8  •  512 rest hosts  •  durations 0.25 to 0.5')
label(489,33,'Noise depends on preparation',20,w=700)
label(489,57,'Mean field variance per site  •  unit area  •  log scale')
for v in range(0,11,2):
    y=290-20*v;label(28,y+5,str(v));line(56,y,425,y)
for v in [.25,.5,1,2,4,8,16]:
    y=290-111*log10(v/.25);label(490,y+5,str(v));line(531,y,891,y)
for v in [0,1,2,4,6,8]:label(52+46*v,311,str(v))
line(56,290,424,98,blue,2)
line(56,290,56+46*2/1.2,250,red,2)
line(56+46*2/1.2,250,424,250,red,2)
for s in rows('rates'):
    if s[0]=='slope' and s[9:11]==['8','1'] and s[12]=='0.5':
        x=56+46*float(s[11]);y=290-20*float(s[13]);e=40*float(s[14])
        line(x,y-e,x,y+e,blue,2);dot(x,y,blue)
series=[s for s in rows('spectral') if s[0]=='mean']
for i,r in enumerate(series):
    x=531+72*i;label(x-8,311,r[6])
for c,index in [(blue,10),(red,13)]:
    xy=[(531+72*i,290-111*log10(float(s[index])/.25)) for i,s in enumerate(series)]
    for a,b in zip(xy,xy[1:]):line(*a,*b,c,2)
    for p in xy:dot(*p,c)
label(207,334,'Width R');label(668,334,'Event count')
label(35,364,'Linear prediction and data ± 2 SE',13,blue,700)
label(302,364,'Plateau at 2',13,red,700)
label(511,364,'Propagated SJ',13,blue,700)
label(720,364,'Past-only oscillators',13,red,700)
print('</g></svg>')
