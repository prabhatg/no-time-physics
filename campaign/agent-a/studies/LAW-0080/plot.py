import json
rows=json.load(open('directed.json'))
rows=[z for z in rows if not z['offset']]
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="360" viewBox="0 0 900 360"><title>Centered pairs, absolute differences between charge laws</title><rect width="900" height="360" fill="#f4f7fa"/><g font-family="sans-serif" fill="#142f45">')
def text(x,y,s,size=15):
    print(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
text(25,34,'Same original flags, different double-gap clocks',23)
text(25,60,'Centered cases grouped by bath fraction. Each sign gives the same absolute differences.')
for j,(name,color,label) in enumerate([('dx','#565c67','Original X probability'),('dy','#00796b','Directed port probability'),('db','#ad441f','Complex B distance')]):
    x=105+258*j
    text(x,102,label,16)
    for l,frac in enumerate(['1/4','2/3','7/8']):
        y=148+61*l
        if j==0:text(25,y+5,frac,17)
        v=rows[l][name]
        print(f'<rect x="{x}" y="{y-9}" width="168" height="18" fill="#e0e7ee"/><rect x="{x}" y="{y-9}" width="{210*v:.6f}" height="18" fill="{color}"/>')
        text(x+175,y+5,f'{v:.3f}')
    text(x,310,'0',13)
    text(x+147,310,'0.8',13)
text(25,341,'LAW-0080   /   Simulated unconditional readings   /   Dimensionless, rounded to three decimals',13)
print('</g></svg>')
