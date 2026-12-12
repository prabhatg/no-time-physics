import json
r=json.load(open('echo-targets.json'))
print('<svg xmlns="http://www.w3.org/2000/svg" width="920" height="365" viewBox="0 0 920 365"><title>Forecast error with the same and a fresh bath record</title><rect width="920" height="365" fill="#f6f8fa"/><g font-family="sans-serif" fill="#182e45">')
def text(x,y,s,k=15):print(f'<text x="{x}" y="{y}" font-size="{k}">{s}</text>')
text(28,36,'Can the same physical contact be repeated?',24)
text(28,64,'Each point is one conditional double-clock reading. Log scales show the 0.01 acceptance threshold.')
import math
def pos(v):return math.log10(v)
def X(v):return 98+165*(pos(v)+4)
def Y(v):return 293-44*(pos(v)+5)
for v in [.001,.01,.1,1]:
    xx=X(v)
    print(f'<path d="M{xx} 83V300" stroke="#abb9c6"/>')
    text(xx-11,319,str(v),13)
for v in [.0001,.001,.01,.1,1]:
    yy=Y(v)
    print(f'<path d="M97 {yy}H758" stroke="#c6d0d9"/>')
    text(28,yy+5,str(v),13)
print(f'<path d="M{X(.01)} 82V300M97 {Y(.01)}H758" stroke="#40556b" stroke-dasharray="4 4"/>')
for z in r:
    c='#03776c' if z['rule']=='repeat' else '#bc4d24'
    print(f'<circle cx="{X(z["radius"]):.3f}" cy="{Y(z["error"]):.3f}" r="3.6" fill="{c}" opacity=".60"/>')
text(775,135,'Fresh record')
text(775,239,'Same record')
text(29,93,'Error',13)
text(300,347,'Predicted error bound (dimensionless)',15)
print('</g></svg>')
