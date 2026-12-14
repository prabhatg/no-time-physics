import json
x=json.load(open('sharp-records.json'))
print('<svg xmlns="http://www.w3.org/2000/svg" width="910" height="340" viewBox="0 0 910 340"><title>Parity and exact charge records compared after two exchanges</title><rect width="910" height="340" fill="#f5f7fb"/><g font-family="sans-serif" fill="#17344c">')
def text(x,y,s,k=15):print(f'<text x="{x}" y="{y}" font-size="{k}">{s}</text>')
text(25,36,'What survives a record of charge?',25)
text(25,64,'Signed double-gap signal after each writer outcome. Both records give zero single-unit fringe.')
for y,t in [(100,0.25),(150,0),(200,-.25),(250,-.5)]:
    print(f'<path d="M90 {y}H635" stroke="#b0c4d0"/>')
    text(25,y+5,str(t))
for i,z in enumerate(x[1:16:4]):
    xx=155+136*i
    v=z['F2'][0]
    yy=150-200*v
    print(f'<path d="M{xx} 150V{yy}" stroke="#0a776a" stroke-width="46"/><circle cx="{xx}" cy="150" r="6" fill="#be5925"/>')
    text(xx-11,278,''.join(str(e) for e in z['case'][3:5]),17)
    text(xx-28,301,str(round(100*z['p'],1))+'%')
text(664,125,'Parity only',18)
text(664,148,'Green bars show +1/6 or −1/2.')
text(664,192,'Exact charge',18)
text(664,215,'Orange dots stay at zero.')
text(90,328,'Writer outcomes and their probabilities. All six charge and orientation settings agree.',14)
print('</g></svg>')
