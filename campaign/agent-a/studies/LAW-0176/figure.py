from pathlib import Path
a=[]
def add(s):a.append(s)
def label(x,y,t,size=15,color='#162947',weight=400):
    add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{t}</text>')
def line(x,y,X,Y,c):
    add(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="2"/>')
def dot(x,y,c):
    add(f'<circle cx="{x}" cy="{y}" r="5.3" fill="{c}"/>')
add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 398"><rect width="1000" height="398" fill="#f7fafc"/><g font-family="sans-serif">')
label(35,42,'One link state, two tests',25,weight=650)
label(35,70,'Fixed density, 32 shared orders at each diameter. Clock and ruler use the original count records.')
logs=Path('evaluate.log').read_text().splitlines()
c=[float(l.split()[-1]) for l in logs if ' RMS ' in l]
u=[float(l.split()[4]) for l in logs if l.startswith('W per')]
for start,title,data,top,low,fmt,col in [(32,'Asynchronous distance RMS',[100*v for v in c],6,0,'%.2f%%','#006d72'),(514,'Gauge weight per generator',u,3,-5,'%.3f','#aa4428')]:
    label(start,115,title,18,weight=650)
    pts=[]
    for v in ([0,2,4,6] if start==32 else [-4,-2,0,2]):
        y=334-184*(v-low)/(top-low)
        label(start,y+6,str(v))
        line(start+33,y,start+411,y,'#ab8e75' if v==-4 else '#dde6ed')
        if v==-4:label(start+141,y-7,'Continuum target −4',14,'#873317')
    for i,d in enumerate(data):
        x=start+84+i*137
        y=334-184*(d-low)/(top-low)
        label(x-10,364,str(20+10*i))
        pts.append((x,y))
        dot(x,y,col)
        label(x-20,y-13,fmt%d,15,col)
    for p,q in zip(pts,pts[1:]):line(*p,*q,col)
label(366,388,'Outer diameter in event spacings',14)
Path('response.svg').write_text(''.join(a)+'</g></svg>\n')
