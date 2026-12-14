from csv import DictReader
rows=list(DictReader(open('decision.csv')))[:2113]
a=[r['allListedFirst'] for r in rows if r['allListedFirst']]
counts=[len(a),sum(i not in ('a_up','a_down') for i in a),sum(i in ('c','d','PASS') for i in a),sum(i in ('d','PASS') for i in a),a.count('PASS')]
assert counts==[2012,309,4,4,0]
print('<svg xmlns="http://www.w3.org/2000/svg" width="840" height="340" viewBox="0 0 840 340"><rect width="840" height="340" fill="#f5f8fa"/>')
def label(x,y,t,n=17):
 print(f'<text x="{x}" y="{y}" fill="#123550" font-family="sans-serif" font-size="{n}">{t}</text>')
label(18,34,'Oxford spectra remaining at each charge test',24)
label(18,63,'All listed singlets provisionally present • one count per DownSpec record',16)
for i,(name,m) in enumerate(zip(['Downstairs fields available','Both rank-three supports','Dressed trilinear forbidden','No bare dimension-five term','One exact light pair feeds both'],counts)):
 y=100+45*i
 label(18,y,name)
 print(f'<rect x="322" y="{y-17}" width="{m*0.215:.3f}" height="20" fill="#0c746e"/>')
 label(330+.215*m,y,str(m))
label(18,321,'The four final candidates before Higgs mixing share one spectrum. Bar length is linear.',15)
print('</svg>')
