"""Index prior reports for related experimental claims. Run inside the full checkout."""
from pathlib import Path
import hashlib,re
here=Path(__file__).resolve().parent
topics={'elastic':r'elastic|acoustic|strain|phonon|speed of sound|compression','spin':r'gyromagnetic|spin.gravity|spin coupling|nucleon spin|magnetic dipole|isovector','spectral':r'passiv|spectral weight|spectral matrix|spectral density|Kramers.Kronig|susceptibilit|sum rule|causal medium','thermal':r'thermal noise|fluctuation.dissipation|noise spectrum|Langevin','boundary':r'finite body|finite probe|boundary condition|normal mode|counterterm'}
exceptions={14:'../../proposals/LAW-0014/README.md',29:'../LAW-0029/localization/README.md',31:'../LAW-0031/report.md'}
rows=['law\tsource\tsha256\ttopics']
for i in range(1,477):
    if i==30:
        rows.append('0030\thttps://github.com/prabhatg/no-time-physics/issues/65\tissue only\tthermal forecast')
        continue
    path=exceptions.get(i,'../LAW-%04d/README.md'%i)
    if not (here/path).is_file():
        path='../LAW-%04d/result.md'%i
    data=(here/path).read_bytes()
    hits=','.join(n for n,rx in topics.items() if re.search(rx,data.decode(),re.I)) or '-'
    rows.append('%04d\t%s\t%s\t%s'%(i,path,hashlib.sha256(data).hexdigest(),hits))
Path('prior.tsv').write_text('\n'.join(rows)+'\n')
for name in topics:
    print(name,sum(name in line.split('\t')[-1].split(',') for line in rows[1:]))
