"""Read the 200 parent reports. Render the manually prepared comparison with source hashes."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1])
base='7c6719081e90d84a722bf6f6f9b9d3162aa18262'
url='https://github.com/prabhatg/no-time-physics/blob/'+base+'/campaign/agent-a/studies/'
index=(root/'docs/evidence.md').read_text()
rows=[];manifest=[];catalog=[]
for k,l in enumerate(Path('lessons.txt').read_text().splitlines()):
    span,subject,decision=l.split('|')
    start,end=map(int,span.split('–'))
    assert start==103+k*5 and end==start+4
    links=[]
    for i in range(start,end+1):
        code='LAW-%04d'%i
        path='campaign/agent-a/studies/'+code+'/README.md'
        raw=(root/path).read_bytes()
        t=raw.decode()
        assert code in index and len(raw)>300
        sha=hashlib.sha256(raw).hexdigest()
        manifest.append(sha+'  '+path)
        title=t.splitlines()[0].replace(code,'').strip('# ·:–—-• ')
        link=url+code+'/README.md'
        links.append('[%04d](%s)'%(i,link))
        # excerpts are retrieval aids only. The five-report decisions are written separately.
        candidates=[s for s in t.splitlines() if len(s)>100 and s[0] not in '[|#!' and not s.startswith(('**Candidate mechanism','**Proposed','**Protocol','**Forecast'))]
        p=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',candidates[0]).replace('**','')
        parts=re.split(r'(?<=[.!?])\s+',p)
        p=' '.join(parts[:2]) if len(parts[0])<52 else parts[0]
        if len(p)>300:p=p[:296].rsplit(' ',1)[0]+'…'
        catalog.append(f'**[{code}]({link}) · {title}**\n\n> {p}')
    rows.append('| '+' '.join(links)+' | '+subject+' | '+decision+' |')
assert len(set(manifest))==200
Path('reports.sha256').write_text('\n'.join(manifest)+'\n')
Path('catalog.md').write_text('# Source map for the 200-report review\n\nFirst substantive sentence excerpts selected mechanically for navigation. Use the linked report for qualifications. [Synthesis](review.md) · [All hashes](reports.sha256)\n\n'+'\n\n'.join(catalog)+'\n')
Path('review.md').write_text(Path('review-head.txt').read_text()+'\n'+'\n'.join(rows)+'\n')
