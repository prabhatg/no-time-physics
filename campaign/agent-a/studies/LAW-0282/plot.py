import math
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 370" width="920" height="370"><rect width="920" height="370" fill="#f7fafc"/><g font-family="sans-serif" fill="#152940">')
def label(x,y,s,size=14,c='#152940',anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(p,c,w):
    pts=' '.join(f'{x:.3f},{y:.3f}' for x,y in p)
    print(f'<polyline stroke="{c}" stroke-width="{w}" points="{pts}" fill="none"/>')
blue='#1659a2';red='#aa381d';gray='#4c6077'
label(28,35,'At the tuned threshold, one polarization stays soft',23)
label(28,62,'Collective model at zero microscopic coupling   ·   inverse auxiliary response 1 − λ/640',15,gray)
for j in range(5):
    y=289-45*j
    line([(78,y),(500,y)],'#c8d4e0',1)
    label(67,y+5,f'{j/8:g}',14,gray,'end')
    label(78+105.5*j,315,['0','π/4','π/2','3π/4','π'][j],14,gray,'middle')
line([(78+422*i/200,289-180*(1-math.cos(math.pi*i/400))) for i in range(201)],blue,3.5)
line([(78,289),(500,289)],red,4)
label(374,155,'Cross',17,blue)
label(384,277,'Plus',17,red)
label(289,348,'Momentum along axis four',15,gray,'middle')
label(552,115,'Plus has a plane of zeros',19,red)
label(552,145,'Any momentum with q₁ = q₂ = 0 gives',15)
label(552,168,'zero restoring force for h₁₁ = −h₂₂.',15)
label(552,215,'Cross has quadratic stiffness',19,blue)
label(552,245,'For small axis momentum t the cross',15)
label(552,268,'response rises as t²/16. The two modes',15)
label(552,291,'cannot share one Einstein kernel.',15)
print('</g></svg>')
