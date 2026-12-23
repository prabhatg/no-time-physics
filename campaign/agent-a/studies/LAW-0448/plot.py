from waves import trajectory,mode
from binding import simulate
import numpy as np
p=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="402" viewBox="0 0 1040 402" font-family="sans-serif" fill="#162d42">','<rect width="1040" height="402" fill="#fafafa"/>']
def label(x,y,s,size=15,color='#162d42',anchor='start'):
    p.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>')
def line(x,y,X,Y,c='#d9e0e6'):
    p.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}"/>')
def plot(x,data,span,lo,hi,c):
    pts=' '.join('%.2f,%.2f'%(x+i*412/span,304-200*(v-lo)/(hi-lo)) for i,v in enumerate(data))
    p.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.3"/>')
dark='#0a716c'
red='#b63e18'
label(26,33,'LAW-0448    /    Where does the wave energy come from?',23)
for x,title,labels in [(72,'Fixed source   ·   wave energy / F²',[0,128,256,384,512]),(580,'Reciprocal model   ·   amplitude',[-.1,-.05,0,.05,.1])]:
    label(x,76,title,18)
    for i,val in enumerate(labels):
        y=304-50*i
        line(x,y,x+412,y)
        label(x-9,y+5,str(val),14,anchor='end')
        label(x+103*i,328,str(16*i),14,anchor='middle')
    label(x+206,350,'Update count',14,anchor='middle')
for a,c in [(1/6,dark),(1-1/np.sqrt(2),red)]:
    plot(72,[0,*trajectory(mode(1,a))[1]],64,0,512,c)
_,z,_=simulate()
for i,c in enumerate([red,dark]):
    plot(580,z[:65,i],64,-.1,.1,c)
label(72,382,'Resonance',16,red)
label(210,382,'Detuned control',16,dark)
label(580,382,'Matter',16,red)
label(696,382,'Wave',16,dark)
p.append('</svg>')
open('response.svg','w').write('\n'.join(p)+'\n')
