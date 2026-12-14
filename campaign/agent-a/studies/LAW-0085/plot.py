import json
s=json.load(open('support-score.json'))['summary']
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 870 335" role="img">
<title>Accepted predictions out of 144 as calibration support increases</title>
<rect width="870" height="335" fill="#f6f8fa"/>
<g font-family="sans-serif" fill="#162b42">
<text x="27" y="38" font-size="23" font-weight="bold">Which clock predictions survive the reversal test?</text>
<text x="27" y="69" font-size="16">144 simulated readings per row · absolute error limit 0.01</text>""")
for i in range(3):
    y=100+57*i
    a=sum(d['accepted'][i] for d in s.values())
    u=sum(d['unsafe'][i] for d in s.values())
    print(f'<text x="27" y="{y+23}" font-size="16">{i+1} marker state'+('s' if i else '')+'</text>')
    x=190
    for size,color in zip([a-u,u,144-a],['#167467','#b14226','#d6dfe8']):
        if size:
            print(f'<rect x="{x}" y="{y}" width="{size*4.4}" height="34" fill="{color}"/>')
            print(f'<text x="{x+size*2.2}" y="{y+23}" text-anchor="middle" font-size="17" fill="{"white" if color!="#d6dfe8" else "#162b42"}">{size}</text>')
            x+=size*4.4
for j,(c,t) in enumerate(zip(['#167467','#b14226','#d6dfe8'],['Accepted within limit','Accepted above limit','Refused'])):
    print(f'<rect x="{27+288*j}" y="285" width="16" height="16" fill="{c}"/><text x="{52+288*j}" y="299" font-size="16">{t}</text>')
print('</g></svg>')
