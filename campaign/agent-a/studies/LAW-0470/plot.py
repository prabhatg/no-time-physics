from counts import *
from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="460" viewBox="0 0 1080 460">','<rect width="1080" height="460" fill="#f4f7f9"/>']
ink='#192c41'
colors=['#135987','#008172','#aa4c11','#76509e']
def label(x,y,t,size=15,c=ink,anchor='start',w=400):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c='#cdd7de',width=1):
    svg.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{width}"/>')
label(36,44,'Four readings',24,ink,'start',700)
label(36,74,'Probability of each remainder',16)
label(425,44,'Predicted charge distribution',24,ink,'start',700)
label(425,74,'Each color groups integer changes with the same remainder.',16)
S,Z,r,a=config('B',1.5)
G=lambda z:pgf(S,Z,r,z)
J,p=histogram(S,Z,r,45)
for i in range(4):
    y=352-74*i
    line(84,y,362,y)
    label(72,y+5,f'{20*i}%',14,ink,'end')
for j,freq in enumerate(residues(G)):
    x=118+j*70
    y=352-freq*370
    line(x,352,x,y,colors[j],42)
    label(x,round(y-10),f'{freq*100:.1f}%',14,colors[j],'middle',700)
    label(x,376,j,16,colors[j],'middle',700)
label(221,408,'Charge change modulo 4',16,ink,'middle')
for i in range(6):
    y=122+46*i
    line(505,y,1043,y)
    label(495,y+5,['1','0.1','0.01','0.001','0.0001','0.00001'][i],14,ink,'end')
for k in range(-6,7):
    val=p[J==k][0]
    x=523+42*k+252
    y=122-46*np.log10(val)
    line(x,352,x,y,colors[k%4],23)
    label(x,376,k,15,ink,'middle')
label(775,408,'Outgoing minus incoming charge, logarithmic probability',15,ink,'middle')
label(36,442,'One mode of the ordered droplet at rotating frequency 1.5. The plot shows only the central 13 outcomes.',15)
Path('four.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
