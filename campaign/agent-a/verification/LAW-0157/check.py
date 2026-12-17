"""Compare the ten study archives and two review archives with their Git trees."""
from pathlib import Path
import hashlib, csv, sys, zipfile
agent = Path(__file__).resolve().parents[2]
def sha(data):
    return hashlib.sha256(data).hexdigest()
def check(table):
    manifest = table['MANIFEST.sha256'].decode('utf8').splitlines()
    for line in manifest:
        h, key = line.split(maxsplit=1)
        if sha(table[key.removeprefix('./')]) != h:
            raise ValueError(key)
    return len(manifest)
out = csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['study','files','zip_manifest_entries','tree_manifest_entries','zip_sha256','tree_manifest_sha256','post_review_differences'])
for num in range(148,158):
    name = f'LAW-{num:04}'
    for study in ([name,name+'-review'] if num in (148,150) else [name]):
        z = agent/'archives'/(study+'.zip')
        digest = sha(z.read_bytes())
        if digest != z.with_suffix('.sha256').read_text().split()[0]:
            raise ValueError(z)
        if not (z.parent/(study+'-clean.log')).stat().st_size:
            raise ValueError('missing log for '+study)
        with zipfile.ZipFile(z) as f:
            contents = {k.removeprefix(study+'/'):f.read(k) for k in f.namelist() if not k.endswith('/')}
        root = agent/'studies'/study
        tree = {k:(root/k).read_bytes() for k in contents}
        delta = sorted(k for k in contents if tree[k]!=contents[k])
        if any(k!='MANIFEST.sha256' and not k.endswith('.md') for k in delta):
            raise ValueError(delta)
        out.writerow([study,len(contents),check(contents),check(tree),digest,sha(tree['MANIFEST.sha256']),' '.join(delta)])
