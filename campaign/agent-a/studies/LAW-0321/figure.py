from ensemble import *
y=np.loadtxt('mobile.dat')
print('''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="425" viewBox="0 0 960 425" font-family="DejaVu Sans, sans-serif" fill="#162b43">
<title>Source cost versus central count, and the resulting mean count shifts</title>
<rect width="960" height="425" rx="12" fill="#f6f8fa"/>
<text x="36" y="43" font-size="23" font-weight="bold">Positive costs can push counts in opposite directions</text>
<text x="36" y="75" font-size="15">Conditional free energy relative to count 3</text>
<text x="510" y="75" font-size="15">Change in mean central count</text>''')
def line(x,y,a,b,c='#c4ced9',w=1):
    print(f'<path d="M{x:.2f} {y:.2f}L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
def text(x,y,s,c='#162b43',a='middle'):
    print(f'<text x="{x:.2f}" y="{y:.2f}" font-size="14" fill="{c}" text-anchor="{a}">{s}</text>')
for i in range(-1,4):
    v=287-55*i
    line(90,v,430,v);text(79,v+5,f'{.2*i:.1f}',a='end')
for i in range(5):text(90+85*i,370,str(i+3))
text(260,400,'Central count')
line(827,102,827,357,'#73879c')
for i,(name,c) in enumerate([('Fundamental','#117367'),('Adjoint','#b14221'),('Mobile M = 2 (+)','#2b55a2')]):
    if i==2:z=y[(y[:,3]==2)&(y[:,4]==1),6]
    else:z=collect(jtoggle=[.5,1][i])[1][:,0]-S0[:,0]
    f=[]
    for k in range(3,8):
        a=counts[:,1]==k
        f.append(-.5*np.log(P0[a]@np.exp(z[a])/sum(P0[a])))
    for j,u in enumerate(f):
        x=90+85*j;v=287-(u-f[0])*275
        if j:line(x-85,prev,x,v,c,3)
        print(f'<circle cx="{x}" cy="{v:.2f}" r="5" fill="{c}"/>')
        prev=v
    s=(softmax(np.log(P0)+z)-P0)@counts[:,1]
    v=153+i*85
    text(510,v-20,name,c,'start')
    line(827,v,827+780*s,v,c,18)
    text(827+780*s+(-8 if s<0 else 8),v+5,f'{s:+.3f}',c,'end' if s<0 else 'start')
text(827,380,'0')
print('</svg>')
