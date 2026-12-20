"""Cross-check review coverage. An optional full checkout checks the original bytes too."""
from pathlib import Path
import sys,csv,re,subprocess
rows=list(csv.DictReader(open('history.csv')))
links=[]
for n in (255,290,325):
    links+=re.findall(r'^\|\s*\[(0\d{3})\]\(\.\./LAW-\1/README.md\)',Path(f'review{n}.md').read_text(),re.M)
assert sorted(links)==[r["law"] for r in rows]==[f'{i:04d}' for i in range(255,355)]
assert len(set(r["blob"] for r in rows))==100
if len(sys.argv)>1:
    for r in rows:
        path=Path(sys.argv[1])/('LAW-'+r['law'])/'README.md'
        assert path.stat().st_size==int(r['bytes'])
        assert subprocess.check_output(['git','hash-object',str(path)],text=True).strip()==r['blob']
print(len(rows),'linked reports',sum(int(r['bytes']) for r in rows),'source bytes')
