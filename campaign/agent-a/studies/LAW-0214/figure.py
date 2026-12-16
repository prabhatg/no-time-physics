import math
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 470" width="920" height="470">
<rect width="920" height="470" fill="#f7fafc"/>
<g font-family="sans-serif" fill="#15334c">
<text x="34" y="43" font-weight="bold" font-size="24">What does one more decimal of accuracy cost?</text>
<text x="34" y="73" font-size="16">Mean retained event density • exponential stress benchmark, mean squared mass = 1</text>''')
def xy(i,y):return '%.2f,%.2f'%(73+i*19,369-y*29)
for y in [0,2,4,6,8]:
 yy=369-y*29
 print(f'<line x1="73" y1="{yy}" x2="681" y2="{yy}" stroke="#c6d4dc"/><text x="52" y="{yy+5}" font-size="14">{y}</text>')
for i in range(0,33,4): print(f'<text x="{73+i*19}" y="394" text-anchor="middle" font-size="14">{i}</text>')
for j,col,label in [(2,'#00796f','Feasible ceiling'),(0,'#607d96','Leading term'),(-2*(math.log(6)+1),'#ad4431','Necessary floor')]:
 f=lambda i:max(0,(i*math.log(10)+j)*3/(8*math.pi))
 pts=" ".join(xy(i/10,f(i/10)) for i in range(321))
 print(f'<polyline points="{pts}" stroke="{col}" stroke-width="3" fill="none"/>')
 print(f'<text x="694" y="{369-29*f(32)+5:.2f}" font-size="15" fill="{col}">{label}</text>')
print('''<text x="378" y="425" text-anchor="middle" font-size="16">Digits of uniform accuracy, −log₁₀ δ</text>
<text x="34" y="455" font-size="14">Each extra digit adds about 0.275 to the leading cost. A single underlying order may require much higher peak density.</text>
</g></svg>''')
