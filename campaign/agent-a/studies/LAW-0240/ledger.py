"""Compile the review ledger from independently checked rows and the proof reports."""
import csv,re,io,hashlib
from pathlib import Path
fields='id start end theorem claim hypotheses metric clock ruler prior status switch'.split()
seen=set()
coverage=set()
rows=[]
for mod in ['early','middle','late','.']:
    f,source,log=('rows.csv','Ledger.lean','Ledger.log') if mod!='.' else ('two.csv','Record.lean','Record.log')
    P=Path(mod)
    data=csv.DictReader((P/f).open())
    assert data.fieldnames==fields
    listing=(P/log).read_text()
    code=(P/source).read_text()
    assert not re.search(r'\b(sorry|admit|axiom)\b',code)
    assert not re.search('warning:|error:|sorryAx',listing)
    names=re.findall("^'([^']+)' (?:depends on axioms|does not depend on any axioms)",listing,re.M)
    supplied=set()
    for row in data:
        assert set(row)==set(fields) and all(s.strip() for s in row.values())
        ident=row['id']
        assert ident not in seen
        seen.add(ident)
        name=row['theorem']
        assert names.count(name)==1 and name not in supplied,name
        supplied.add(name)
        start,end=int(row['start']),int(row['end'])
        assert 39<=start<=end<=239
        coverage.update(range(start,end+1))
        rows.append(row)
    if mod!='.': assert supplied==set(names)
assert coverage==set(range(39,240)) and len(rows)==44
out=io.StringIO()
writer=csv.DictWriter(out,fields,lineterminator='\n')
writer.writeheader()
writer.writerows(rows)
print(out.getvalue(),end='')
