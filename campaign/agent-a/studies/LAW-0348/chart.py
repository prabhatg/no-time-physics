from pathlib import Path
import math
o=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="550" viewBox="0 0 1120 550" role="img" aria-label="Fewer than half the unequal-age rulers at dose 96 give a defined answer. High-dose errors fall below fifteen percent.">','<rect width="1120" height="550" fill="#fbfbf8"/>']
ink='#122e43';green='#027569';rust='#b54321';grey='#456478'
def label(x,y,t,size=16,c=ink,a='start',weight=400):
    o.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-weight="{weight}" text-anchor="{a}" fill="{c}" font-size="{size}">{t}</text>')
def rect(x,y,w,h,c):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
label(32,36,"LAW-0348    /    SEPARATE CLOCK AND RULER TESTS",15,green,weight=700)
label(32,83,"How many shared records make a usable ruler?",32,weight=700)
label(33,116,"4,096 synthetic preparations per dose. Lower error is better. The dashed line marks the 15% target.",18,grey)
label(33,168,"Simultaneous tips",21,weight=700)
label(33,196,"RMS error on defined readings",16,grey)
label(608,168,"Unequal ages, inferred from records",21,weight=700)
label(608,196,"RMS error and share of undefined readings",16,grey)
rows=[l.split() for l in Path('experiment.log').read_text().splitlines() if l.startswith(('ray lost','bulk lost','ruler lost'))]
for i,m in enumerate([24,48,96]):
    y=252+i*79
    label(34,y+4,str(m),17,ink,weight=700)
    for j in range(3):
        row=rows[i*3+j]
        v=float(row[10])*100
        width=5.42*v
        rect(97,y-25+18*j,width,13,[ink,green,rust][j])
        label(105+width,y-14+18*j,'%.1f%%'%v,14)
for i,row in enumerate(Path('ranging.log').read_text().splitlines()[2:]):
    r=row.split();y=247+i*59;v=100*float(r[3])
    label(609,y+4,r[0],17,ink,weight=700)
    rect(680,y-10,v*5.42,19,rust if v>15 else green)
    label(689+v*5.42,y+5,"%.1f%%"%v,15)
    label(1080,y+5,"%.1f%% lost"%(100*int(r[2])/4096),15,grey,'end')
for x in (97,680):
    v=x+15*5.42
    o.append(f'<path d="M {v} 212 V 446" stroke="#7e8c93" stroke-width="1.6" stroke-dasharray="4 4"/>')
for x,c,t in [(36,ink,'Bulk clock'),(178,green,'Ray clock'),(324,rust,'Ruler')]:
    rect(x,471,14,14,c);label(x+22,484,t,16)
label(608,484,"Both higher doses pass the added test.",16,green,weight=700)
label(34,526,"Rows show expected parent counts. The second test uses a different pair of tips. Both readers assume the same flat cone law.",15,grey)
o.append('</svg>')
Path('records.svg').write_text('\n'.join(o)+'\n')
