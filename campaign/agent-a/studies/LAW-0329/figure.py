import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 550" width="1040" height="550" font-family="sans-serif">')
print('<rect width="1040" height="550" fill="#f5f8fa"/>')
blue='#173451';teal='#007c73';orange='#b24c23'
def text(x,y,label,size=17,col=blue,b=400,align='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="{b}" text-anchor="{align}">{label}</text>')
def line(x,y,u,v,col=blue,w=2):
    print(f'<path d="M {x} {y} L {u} {v}" stroke="{col}" stroke-width="{w}"/>')
def dot(x,y,c):
    print(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>')
text(36,48,'What can distinguish two curvature couplings?',30,blue,700)
text(36,83,'Two separate massless scalar tests   /   leading gravitational response   /   synthetic results',18)
line(35,105,1002,105,'#cbd8df')
text(36,147,'Spherical cavity',23,blue,700)
text(36,176,'RMS per G, in thousandths of cavity units',16)
A=np.loadtxt('cavity.dat')
B=A[(A[:,0]==64)&(A[:,1]==0)&(A[:,2]==0)]
for i,title in enumerate(['Wall echo','Radial ruler','Inner echo']):
    y=221+82*i
    text(36,y+12,title,17)
    for j,c in enumerate([teal,orange]):
        x=164;u=1000*B[j,i+4];end=x+u*16
        line(x,y+23*j,round(end,2),y+23*j,c,13)
        text(round(end+10,2),y+5+23*j,'%.3f'%u,16,c,600)
line(525,134,525,460,'#cbd8df')
text(565,147,'Unbounded vacuum',23,blue,700)
text(565,176,'Normalized Ricci correlation at three vertices',16)
P=[(793,218),(722,341),(864,341)]
for i,(x,y) in enumerate(P):line(x,y,*P[i-1],blue,2)
for i,(x,y) in enumerate(P):dot(x,y,blue)
text(793,312,'R',26,blue,700,'middle')
text(793,387,'Equal two-point spectra',18,blue,500,'middle')
text(793,418,'+0.8165     /     −0.8165',24,blue,700,'middle')
text(793,447,'Opposite three-point signs',17,blue,500,'middle')
line(35,475,1002,475,'#cbd8df')
for i,(c,label) in enumerate([(teal,'ξ = 0'),(orange,'ξ = 1/6')]):
    dot(48+124*i,512,c)
    text(65+124*i,518,label,17,c,700)
text(320,518,'Cavity key at left. Triangle signs correspond to ξ = 0 and 1/3.',16)
print('</svg>')
