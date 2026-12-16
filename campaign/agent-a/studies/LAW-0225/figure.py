from math import pi,sin,asin
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="465" viewBox="0 0 900 465" font-family="DejaVu Sans, sans-serif">')
print('<rect width="900" height="465" fill="#f8fafc"/>')
def label(x,y,s,size=15,c='#1f3648',anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{s}</text>')
def shape(seq,c,th=2):
    print('<polyline stroke="%s" stroke-width="%s" fill="none" points="%s"/>'%(c,th,' '.join('%.3f,%.3f'%p for p in seq)))
label(40,38,'How much invisible energy would half-strength gravity need?',24)
label(40,68,'Coherent rings with equal source energies. The candidate uses a common recovery operation.',16)
X=lambda x:75+490*x
Y=lambda y:367-255*y
for k in range(5):
    v=k/4
    shape([(75,Y(v)),(565,Y(v))],'#cbd5e1',1)
    label(65,Y(v)+5,f'{v:g}',13,anchor='end')
    label(X(v),389,f'{v:g}',13,anchor='middle')
label(74,98,'Minimum hidden / visible energy',14)
label(315,419,'Observed source visibility',15,anchor='middle')
for j,t in enumerate([pi/24,pi/6,pi/4]):
    col=['#c76c20','#017269','#41509e'][j]
    shape([(X(i/500),Y(max(0,2*asin(i/500*sin(t))/t-1))) for i in range(501)],col,3)
    shape([(610,135+j*36),(646,135+j*36)],col,3)
    label(660,140+j*36,['χ = π/12','χ = π/3','χ = π/2'][j],16,col)
label(608,268,'All curves reach 1 at',16)
label(608,291,'perfect visibility. A zero',16)
label(608,314,'lower bound leaves the',16)
label(608,337,'energy test inconclusive.',16)
label(74,448,'Theory curves use exact means. Detector noise weakens the bound.',13)
print('</svg>')
