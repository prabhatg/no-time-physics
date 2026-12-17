from math import sqrt
def xy(w,k):
    l=sqrt(1-w*w)
    e=[.9*(1-l),4.1-sqrt(18.25-(2.4-1.2*l)**2),.16*w*w][k]
    return 88+640*w*w,377-320*e
print('''<svg xmlns="http://www.w3.org/2000/svg" width="940" height="465" viewBox="0 0 940 465">
<title>Minimum energy for a local record</title>
<rect width="940" height="465" fill="#f8fafc"/><g font-family="DejaVu Sans,sans-serif" fill="#142f47">
<text x="35" y="38" font-size="24" font-weight="bold">How much energy does one spin gain from a record?</text>
<text x="35" y="67" font-size="15">Excess energy of the interacting pair at the reference state, in model units</text>'''.replace('one spin gain','the pair gain'))
for i in range(5):
    y=377-64*i
    x=88+160*i
    print(f'<path d="M88 {y}H728" stroke="#c1ced7"/><text x="70" y="{y+5}" text-anchor="end">{i*.2:g}</text><text x="{x}" y="404" text-anchor="middle">{.09*i:g}</text>')
for k,(c,label) in enumerate([('#bb5721','No feedback'),('#006d71','Best feedback'),('#607599','Gap bound')]):
    points=' '.join('%.2f,%.2f'%xy(i/500,k) for i in range(501))
    print(f'<polyline fill="none" stroke="{c}" stroke-width="3" points="{points}"/><text x="749" y="{xy(1,k)[1]+5}" fill="{c}" font-weight="bold">{label}</text>')
print('''<text x="410" y="440" text-anchor="middle" font-size="17">Fisher information about a local rotation</text></g></svg>''')
