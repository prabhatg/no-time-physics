from pathlib import Path
import math
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="508" viewBox="0 0 1120 508">',
'<rect width="1120" height="508" fill="#f7f8f4"/>']
ink='#182f40'; teal='#087465'; red='#b04329'; muted='#586873'
def label(x,y,s,size=15,c=ink,a='start',w=400):
 out.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" font-size="{size}">{s}</text>')
def line(x,y,u,v,c='#d0d8d7',w=1):
 out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
label(35,40,'LAW-0169    /    What survives a change of scale?',24,ink,w=700)
label(35,72,'VERIFIED within the tested clock and additive-momentum models',16,muted)
line(35,90,1080,90)
label(35,126,'Clock bias after one calibration',19,ink,w=700)
label(35,150,'Mean reading / duration, with ±2 standard errors',14,muted)
label(583,126,'Compton rule versus maximum noise',19,ink,w=700)
label(583,150,'Factor above fully coherent constituent variance',14,muted)
def y(v):return 402-(v-.86)*1000
for i in (88,92,96,100,104,108):
 Y=y(i/100)
 label(83,Y+5,'%.2f'%(i/100),14,muted,'end')
 line(95,Y,510,Y,ink if i==100 else '#d0d8d7')
for text in Path('chain/test.log').read_text().splitlines()[2:]:
 n,pos,m,av,se,*_=text.split()
 if pos!='bottom' or n=='0' or m=='count':continue
 j=['512','2048','8192'].index(n)
 x=155+146*j
 if m=='raw':label(x,423,n,14,ink,'middle')
 x+=-11 if m=='raw' else 11
 color=red if m=='raw' else teal
 lo=y(float(av)-2*float(se));hi=y(float(av)+2*float(se))
 line(x,lo,x,hi,color,2)
 for Y in (lo,hi):line(x-5,Y,x+5,Y,color,2)
 out.append(f'<circle cx="{x}" cy="{y(float(av))}" r="5" fill="{color}"/>')
label(300,447,'Mean elements per parent diamond',14,muted,'middle')
label(120,481,'Raw chain',15,red,w=700);label(300,481,'Offset 61/72',15,teal,w=700)
def X(a):return 666+190*math.log10(a)
def Y(f):return 399-26*math.log10(f)
for i in range(0,9,2):
 label(651,Y(10**i)+4,'1' if i==0 else f'10^{i}',14,muted,'end')
 line(666,Y(10**i),1056,Y(10**i),ink if i==0 else '#d0d8d7')
for a in (1,2,5,10,20,50,100):
 label(X(a),423,str(a),14,ink,'middle')
line(X(1),Y(1),X(100),Y(100**(11/3)),red,3)
out.append(f'<circle cx="{X(87)}" cy="{Y(87**(11/3))}" r="5" fill="{red}"/>')
label(1005,203,'87 → 12.9 million',15,red,'end',700)
label(863,447,'Equal-mass constituents (log scale)',14,muted,'middle')
label(862,481,'Any factor above 1 violates additivity',15,red,'middle',700)
Path('scales.svg').write_text('\n'.join(out+['</svg>'])+'\n')
