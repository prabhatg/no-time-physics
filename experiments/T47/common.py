"""Shared utilities for standalone numeric tables, scored comparisons and labeled plots."""
import csv,hashlib,json,sys
from html import escape
from pathlib import Path

ROOT=Path(__file__).resolve().parent
def read(name):
    with (ROOT/name).open(newline='') as handle:
        return list(csv.DictReader(handle))
def load():
    return json.loads((ROOT/'cases.json').read_text())
def fmt(x):
    if isinstance(x,str):return x
    try:return format(float(x),'.12g') if abs(float(x))>=1e-12 else '0'
    except (TypeError,ValueError):return str(x)
def write(out,name,rows):
    rows=list(rows)
    with (Path(out)/name).open('w',newline='') as handle:
        w=csv.DictWriter(handle,fieldnames=rows[0],lineterminator='\n');w.writeheader()
        w.writerows({k:fmt(v) for k,v in row.items()} for row in rows)
def check(out, rows, forecasts, numeric, extras=()):
    if len(rows)!=len(forecasts): raise ValueError('Unequal record counts')
    tests=[]
    for i,(row,ref) in enumerate(zip(rows,forecasts)):
        for k in row:
            if k not in numeric and str(row[k])!=str(ref[k]):raise ValueError((i,k,row[k],ref[k]))
        for k in numeric:
            err=abs(float(row[k])-float(ref[k]))
            tests.append(dict(test=f'{i} {k}',value=err,relation='<=',limit=2e-8,passed=err<=2e-8))
    for name,v,relation,limit in extras:
        tests.append(dict(test=name,value=v,relation=relation,limit=limit,passed=(v<=limit if relation=='<=' else v>=limit)))
    write(out,'checks.csv',[dict(t,passed=str(t['passed']).lower()) for t in tests])
    if not all(t['passed'] for t in tests):raise ValueError([t for t in tests if not t['passed']])
def paired_plot(out,title,units,rows,series):
    width=860; maxval=max(1e-15,max(abs(v) for _,a,b in rows for v in (a,b)))
    height=118+55*len(rows); mid=480; scale=236/maxval
    lines=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title><rect width="100%" height="100%" fill="#fbfbf7"/><g font-family="sans-serif" fill="#193645">',
           f'<text x="16" y="30" font-size="20">{escape(title)}</text><text x="16" y="54" font-size="13">{escape(units)}</text>',
           f'<text x="16" y="78" fill="#17766e">{escape(series[0])}</text><text x="345" y="78" fill="#b35d32">{escape(series[1])}</text>',
           f'<line x1="{mid}" x2="{mid}" y1="86" y2="{height-8}" stroke="#879a94"/>']
    for i,(label,a,b) in enumerate(rows):
        y=98+55*i;lines.append(f'<text x="16" y="{y+10}">{escape(label)}</text>')
        for j,(v,color) in enumerate(((a,'#17766e'),(b,'#b35d32'))):
            x=min(mid,mid+v*scale);h=y+17*j
            lines.append(f'<rect x="{x:.3f}" y="{h}" width="{max(.8,abs(v)*scale):.3f}" height="11" fill="{color}"/><text x="737" y="{h+11}" font-size="13">{v:.5f}</text>')
    (Path(out)/'figure.svg').write_text(''.join(lines)+'</g></svg>\n')
