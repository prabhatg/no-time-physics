from pathlib import Path
import numpy as np
s,u,y,p,k,h=np.loadtxt("motion.csv",delimiter=",",skiprows=1).T
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 888 355" font-family="sans-serif" fill="#0b253e"><title>Exchange feedback and response to source direction</title><rect width="888" height="355" fill="white"/>']
def label(x,y,txt,size=14,fill='#0b253e'):
    a.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{fill}">{txt}</text>')
blue,red,dark='#026b72','#ba421d','#54469e'
for j,title in enumerate(['Response of the two modes','Coupling of two null streams']):
    left=60+436*j
    label(left+169,29,title,18)
    for i in range(5):
        Y=250-48*i
        a.append(f'<path d="M{left} {Y}h342" stroke="#cdd8df"/>')
        label(left-27,Y+4,str(i*2) if j else f'{-.5+.15*i:.2f}')
        label(left+85.5*i,272,str(i*45 if j else i*5))
    label(left+170,300,'Angle in degrees' if j else 'Evolution parameter')
    z=np.cos(np.pi*s/20)
    data=[(4+0*z,red),(4-4*z,dark),(2*(1-z)**2,blue)] if j else [(y,red),(u,blue)]
    for i,(v,color) in enumerate(data):
        yy=250-24*v if j else 250-320*(v+.5)
        coords=' '.join(f'{left+17.1*x:.2f},{Y:.2f}' for x,Y in zip(s,yy))
        dash=['6,4','2,3','none'][i] if j else ['6,4','none'][i]
        a.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.5" stroke-dasharray="{dash}" points="{coords}"/>')
label(146,331,'Internal mode',15,red)
label(310,331,'Mean field',15,blue)
for i,(t,c) in enumerate([('Scalar',red),('+ Current',dark),('+ Stress',blue)]):label(549+117*i,331,t,15,c)
Path('response.svg').write_text('\n'.join(a+['</svg>','']))
