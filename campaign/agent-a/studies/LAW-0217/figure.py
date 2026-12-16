from math import pi,log,log10
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 458" role="img" aria-label="Lower bound on the second moment of absolute two-step transfer versus narrowing squared separation">')
print('<rect width="850" height="458" fill="#fafbf9"/><g font-family="system-ui,sans-serif" fill="#1c3347">')
def label(x,y,s,size=14,anchor='start',color='#1c3347'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def point(x,y):return '%.2f,%.2f'%(85+80*(x-1),360-14*(y+3))
label(30,34,'The cost of matching increasingly small turns',23)
label(30,61,'Minimum second moment of absolute transfer   •   two null steps with depths in [1, 2]',15)
for j in range(-3,16,3):
    print(f'<path d="M{point(1,j)} H725" stroke="#cbd6dc"/>')
    label(74,365-14*(j+3),'10^'+str(j),13,'end')
for i in range(1,10):
    label(85+80*(i-1),386,'10^−'+str(i),13,'middle')
label(406,418,'Upper cut s on squared separation in chart units',16,'middle')
label(406,441,'Retention probability min(1, height⁻ᵖ)   •   exact continuum mean assumed',13,'middle','#486477')
for p,col in [(5,'#005e83'),(6,'#ad4217')]:
    r=p-4
    E=(.5+1/(p-2))/(.25+1/r)
    D=48*pi*.521269392989*(pi*pi/6)**2*E
    pts=[]
    for i in range(161):
        x=1+i/20
        L=2*10**x
        y=-log10(16*D*L**(-r)*(log(L)/r+1/r**2+2/(r*(r+4))))
        pts.append(point(x,y))
    print(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="3.2"/>')
    label(740,365-14*(y+3),'p = '+str(p),16,'start',col)
print('</g></svg>')
