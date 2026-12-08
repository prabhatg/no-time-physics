"""Portable file and display utilities. Scientific rules are in predict.py and observe.py."""
import csv, json, sys
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def inputs():
    return json.loads((ROOT/'inputs.json').read_text())

def table(output,filename,rows):
    with (Path(output)/filename).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def read(filename):
    with (ROOT/filename).open() as f:
        return list(csv.DictReader(f))

def bars(output,title,unit,values):
    """Compare signed quantities with explicit units, a zero line, and value labels."""
    width,height=800,105+35*len(values)
    scale=210/max([abs(v) for _,v in values]+[.01])
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title><rect width="100%" height="100%" fill="#fafafa"/>',
           f'<g font-family="sans-serif" fill="#142e3d"><text x="22" y="30" font-size="18">{escape(title)}</text><text x="22" y="53" font-size="13">{escape(unit)}</text>',
           f'<line x1="475" y1="68" x2="475" y2="{height-10}" stroke="#819096"/>']
    for i,(label,v) in enumerate(values):
        y=75+i*35
        parts.append(f'<text x="22" y="{y+15}">{escape(label)}</text><rect x="{min(475,475+v*scale):.3f}" y="{y}" width="{max(.8,abs(v)*scale):.3f}" height="18" fill="#187c80"/><text x="716" y="{y+15}">{v:+.5f}</text>')
    (Path(output)/'figure.svg').write_text(''.join(parts)+'</g></svg>\n')

def checked(output, checks):
    rows=[dict(check=name,observed=format(value,'.12g'),criterion=format(limit,'.12g'),relation=op,passed=int((value<=limit) if op=='<=' else (value>=limit))) for name,value,op,limit in checks]
    table(output,'checks.csv',rows)
    if not all(r['passed'] for r in rows): raise SystemExit('Failed frozen test: '+str([r for r in rows if not r['passed']]))
