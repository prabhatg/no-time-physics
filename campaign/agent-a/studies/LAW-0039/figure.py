"""Result figure derived from the graph scan and paired intervention ledger."""
import csv
rows=list(csv.DictReader(open('grid.csv')))
traces=list(csv.DictReader(open('ledger.csv')))
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 928 428" width="928" height="428">
<title>Contact limits the gap until the energy barrier can be crossed. Reconnection cannot reveal a full missed turn.</title>
<rect width="928" height="428" fill="#f7f9fc"/><g fill="#102d44" font-family="DejaVu Sans,sans-serif">
<text x="30" y="38" font-size="22" font-weight="bold">One missed turn survives reconnection</text>
<text x="30" y="72" font-size="16">Contact energy scan</text>
<text x="486" y="72" font-size="16">Clock B · completed turns and tooth fractions</text>''']
for r in rows:
    if r['period']!='12':continue
    x=74+16*(int(r['QA'])-9)
    y=94+13*(21-int(r['QB']))
    color='#00736b' if r['bounded']=='1' else '#efc8ac'
    svg.append(f'<rect x="{x}" y="{y}" width="15" height="12" fill="{color}"/>')
for a in (9,14,15,20,28):
    svg.append(f'<text x="{81+16*(a-9)}" y="348" font-size="12" text-anchor="middle">{a}</text>')
for b in (4,11,15,16,21):
    svg.append(f'<text x="65" y="{104+13*(21-b)}" text-anchor="end" font-size="12">{b}</text>')
svg.append('''<text x="173" y="372" font-size="14">A token energy</text>
<text transform="translate(31 260) rotate(-90)" font-size="14">B token energy</text>
<rect x="51" y="392" width="13" height="13" fill="#00736b"/><text x="73" y="404" font-size="14">Bounded gap</text>
<rect x="221" y="392" width="13" height="13" fill="#efc8ac"/><text x="244" y="404" font-size="14">Whole-turn slip possible</text>
<rect x="667" y="94" width="96" height="234" fill="#f9e8c7"/><text x="715" y="111" font-size="12" text-anchor="middle">Contact off</text>''')
for y in range(4):
    svg.append(f'<path d="M507 {328-70*y} h352" stroke="#c2cdd3"/><text x="494" y="{333-70*y}" font-size="13">{y}</text>')
for x in (0,5,10,16,22):
    svg.append(f'<text x="{507+16*x}" y="348" font-size="13" text-anchor="middle">{x}</text>')
for name,color,width in [('continuous','#183b68',5),('interrupted','#aa481e',2.8)]:
    path='M507 328'
    for r in traces:
        if r['run']==name:
            path+=f' H{507+16*int(r["attempt"])} V{328-70*int(r["teethB"])/6:.4f}'
    svg.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}"/>')
svg.append('''<text x="870" y="123" font-size="15" fill="#aa481e">3</text><text x="870" y="193" font-size="15" fill="#183b68">2</text>
<text x="684" y="372" font-size="14" text-anchor="middle">Attempt number in the audit</text>
<text x="525" y="404" fill="#183b68" font-size="14">Continuous contact</text>
<text x="712" y="404" fill="#aa481e" font-size="14">Interrupted contact</text>
</g></svg>''')
open('contact.svg','w').write('\n'.join(svg)+'\n')
