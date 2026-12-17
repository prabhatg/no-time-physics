import csv
rows=[r for r in csv.DictReader(open("scores.csv")) if r["block"]=="8" and r["L"]=="8" and r["mode"]=="0"]
assert len(rows)==16
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 738" font-family="DejaVu Sans, sans-serif"><rect width="1020" height="738" fill="white"/>')
def label(x,y,s,sz=15,c="#263442",weight=400):
    print(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{weight}">{s}</text>')
def line(x,y,a,b,c,w=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
label(30,42,"The largest box does not resolve a common speed",26,weight=700)
label(30,75,"All 16 periodic comparisons at L = 8. Bars show two nominal jackknife errors.",17)
label(30,123,"β     Start     Ray     Lag",16,weight=700)
label(304,123,"Neutral pair / dressed line",16,weight=700)
label(795,123,"Full data usable?",16,weight=700)
def X(x):return 270+(x-.78)*820
print(f'<rect x="{X(.99):.2f}" y="140" width="16.4" height="493" fill="#dcf3df"/>')
for i in range(6):
    x=X(.8+.1*i)
    line(x,140,x,633,"#cad7dd")
    label(x-12,656,"%.1f"%(.8+.1*i))
for i,r in enumerate(rows):
    y=154+i*31
    if i%4==0:line(30,y-14,981,y-14,"#cfdce3")
    cold=r['start']=='0'
    c="#14607d" if cold else "#ac421a"
    for x,s in [(30,r["beta"]),(69,"Cold" if cold else "Hot"),(143,"200" if r["ray"]=="1" else "220"),(215,r["t"])]:
        label(x,y+6,s,c=c)
    a=float(r['PD']);b=2*float(r['PD_se'])
    line(X(a-b),y,X(a+b),y,c,2)
    print(f'<circle cx="{X(a):.2f}" cy="{y}" r="4.6" fill="{c}"/>')
    label(816,y+5,"Yes" if r['all_defined']=="1" else "No",c=c)
label(30,692,"The green band spans 0.99 to 1.01. No interval lies inside it.",16,weight=700)
label(30,718,"The full test also needs both magnetic readings at the leg and pair momenta. Starts remain separate.",14)
print("</svg>")
