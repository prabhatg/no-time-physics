import json
Y=json.load(open('observed.json'))[3][0]
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 520" role="img">
<title>Same charge reference, different recorded histories</title>
<rect width="920" height="520" fill="#f7fafb"/><g font-family="sans-serif" fill="#1b3348">
<text x="32" y="38" font-weight="bold" font-size="23">Does keeping a history change the next reading?</text>
<text x="32" y="67" font-size="16">Seven reference excitations, positive loop. Each point marks one completed return.</text>''')
colors=['#046961','#c24e19','#3959ac']
for i,name in enumerate(['Inspect only at end','Copy after each pass','Fresh thermal partners']):
    x=44+280*i
    print(f'<rect x="{x}" y="88" width="14" height="14" fill="{colors[i]}"/><text x="{x+20}" y="101">{name}</text>')
for j,(metric,labels,title) in enumerate([(4,[1,.5,0,-.5],'Signal parity'),(9,[75,50,25,0],'Cumulative refresh work (kBT)')]):
    top=151+j*190
    print(f'<text x="32" y="{top-16}" font-weight="bold">{title}</text>')
    def y(value):return top+130*(labels[0]-value)/(labels[0]-labels[-1])
    for z in labels:
        print(f'<path d="M84 {y(z)} H878" stroke="{"#7590a2" if z==0 else "#d4e0e6"}"/><text x="68" y="{y(z)+5}" text-anchor="end">{z}</text>')
    for k in ([0,2,1] if j==0 else [2,1,0]):
        points=[(84+i*25.5,y(a[metric])) for i,a in enumerate(Y[k])]
        print('<polyline fill="none" stroke="'+colors[k]+'" stroke-width="'+('5' if k==2 and j==0 else '2.2')+'" points="'+' '.join(f'{x:.2f},{v:.2f}' for x,v in points)+'"/>')
        for x,v in points:print(f'<circle cx="{x}" cy="{v:.2f}" r="2.6" fill="{colors[k]}"/>')
    if j==0:print('<text x="420" y="188" font-size="14">Copied and fresh cases overlap exactly here.</text>')
for i in (1,4,8,12,16,20,24,28,32):
    print(f'<text x="{84+25.5*(i-1)}" y="493" text-anchor="middle">{i}</text>')
print('<text x="480" y="514" text-anchor="middle">Completed returns</text></g></svg>')
